"""Regression tests for statistical calculations and analysis workflows."""
from itertools import combinations, product
import tempfile
import unittest
from pathlib import Path
import json
import numpy as np
import pandas as pd
from scipy import stats
from npsr1_stress.statistics import adjust_pvalues, exact_mean_permutation, batch_permutation, compare
from npsr1_stress import transforms as tx
from npsr1_stress.cca import fit_cca, permutation_test
from npsr1_stress.runner import run


class AnalysisTests(unittest.TestCase):
    def test_holm_preserves_order(self):
        np.testing.assert_allclose(adjust_pvalues([.04,.001,.02],'holm'),[.04,.003,.04])

    def test_exact_permutation_matches_scipy(self):
        a,b = np.array([1.,3.,4.]),np.array([6.,8.,9.])
        expected=stats.permutation_test((a,b),lambda x,y:abs(x.mean()-y.mean()),
            n_resamples=np.inf, alternative='greater').pvalue
        self.assertAlmostEqual(exact_mean_permutation(a,b)['p_raw'],expected)

    def test_batch_permutation_matches_explicit_ols(self):
        d=pd.DataFrame(dict(group=['A','A','B','A','B','B'],batch=['one']*3+['two']*3,
            value=[1.,3.,2.,4.,8.,9.]))
        result=batch_permutation(d,'A','B')
        batch=d.batch.eq('two').to_numpy(float)
        z=d.group.eq('A').to_numpy(float)
        def coefficient(labels):
            return np.linalg.lstsq(np.c_[np.ones(6),batch,labels],d.value,rcond=None)[0][-1]
        observed=coefficient(z)
        null=[]
        for one,two in product(combinations(range(3),2),combinations(range(3,6),1)):
            labels=np.zeros(6);labels[list(one)+list(two)]=1
            null.append(coefficient(labels))
        self.assertAlmostEqual(result['statistic'],observed)
        self.assertEqual(result['allocations'],9)
        self.assertAlmostEqual(result['p_raw'],np.mean(np.abs(null)>=abs(observed)-1e-10))

    def test_pairing_uses_ids_and_rejects_incomplete_pairs(self):
        d=pd.DataFrame(dict(unit_id=['a','b','b','a'],group=['G']*4,
            condition=['BL','D1','BL','D1'],endpoint=['Wake']*4,value=[8.,9.,5.,10.]))
        job=dict(keys=['unit_id','group','endpoint'],a='D1',b='BL')
        result=tx.paired_change(d,job).set_index('unit_id')
        self.assertEqual(result.loc['a','value'],2)
        self.assertEqual(result.loc['b','value'],4)
        with self.assertRaises(ValueError):tx.paired_change(d.iloc[:-1],job)

    def test_independent_comparison_rejects_reused_units(self):
        d=pd.DataFrame(dict(unit_id=['a','b','a','b'],group=['A','A','B','B'],value=[1.,2.,3.,5.]))
        job=dict(id='synthetic',method='welch',a='A',b='B',family='one',correction='none',experimental_unit='mouse')
        with self.assertRaises(ValueError):compare(d,job)

    def test_summary_uses_units_and_undefined_sem(self):
        d=pd.DataFrame(dict(unit_id=['a','b','c'],group=['A','A','B'],value=[2.,4.,9.]))
        s=tx.summary(d,['group']).set_index('group')
        self.assertAlmostEqual(s.loc['A','sem'],1)
        self.assertTrue(np.isnan(s.loc['B','sem']))

    def test_sleep_uses_observed_duration_and_rejects_gaps_in_complete_mode(self):
        d=pd.DataFrame(dict(unit_id=['a','a'],group=['G','G'],condition=['D1','D1'],stage=['Wake','Wake'],
            start_min=[0.,2.],end_min=[1.,3.],stage_minutes=[.2,.6],observed_minutes=[1.,1.]))
        job=dict(stages=['Wake'],windows=[dict(name='window',start_min=0,end_min=3)],coverage='observed',measure='stage_percent',endpoint_prefix='synthetic')
        result=tx.sleep_intervals(d,job)
        self.assertAlmostEqual(result.value.iloc[0],40)
        self.assertAlmostEqual(result.coverage.iloc[0],2/3)
        with self.assertRaises(ValueError):tx.sleep_intervals(d,dict(job,coverage='complete'))

    def test_cfos_weights_sections_within_animals_then_animals_equally(self):
        d=pd.DataFrame(dict(unit_id=['a','a','b'],group=['G']*3,section_id=['one','two','one'],
            left_count=[1,5,9],right_count=[1,5,9]))
        a=tx.cfos_animal_means(d)
        self.assertAlmostEqual(tx.summary(a,['group'])['mean'].iloc[0],12)
        self.assertEqual(a.n_sections.tolist(),[2,1])

    def test_ratios_preserve_zero_denominator_as_missing(self):
        d=pd.DataFrame(dict(unit_id=['a'],group=['G'],numerator=[1.],denominator=[0.]))
        a=tx.ratios(d,dict(numerator='numerator',denominator='denominator',endpoint='ratio'))
        self.assertTrue(np.isnan(a.value.iloc[0]))

    def test_cca_whitening_matches_qr_root(self):
        rng=np.random.default_rng(7)
        x=rng.normal(size=(20,2));y=.3*x+rng.normal(size=(20,2))
        fit=fit_cca(x,y)
        test,_=permutation_test(x,y,19,np.random.default_rng(8))
        self.assertAlmostEqual(fit['rc'],test['rc_qr'])
        self.assertEqual(test['permutations'],19)

    def test_human_pipeline_uses_declared_complete_cases_and_bounded_densities(self):
        from npsr1_stress.human import analyze
        rng=np.random.default_rng(19)
        data=pd.DataFrame(dict(unit_id=[f'synthetic_{i}' for i in range(24)],
            group=['FNSS']*12+['Unaffected']*12,
            sleep_duration_free_h=rng.uniform(4,9,24),ess=rng.uniform(1,15,24),
            cd_risc_10=rng.uniform(10,35,24),phq_8=rng.uniform(0,15,24)))
        cfg=dict(expected_n={p:{'FNSS':12,'Unaffected':12} for p in ['b','c','d']},
            run_cca=True,permutations=19,bootstraps=21,seed=7)
        result=analyze(data,cfg)
        self.assertEqual(len(result['group_tests']),4)
        self.assertEqual(len(result['cca_tests']),4)
        self.assertEqual(len(result['cca_fixed_coordinate_bands']),600)
        for _,part in result['bounded_densities'].groupby(['panel','group','variable']):
            self.assertAlmostEqual(np.trapezoid(part.density,part.x),1)

    def test_cli_chain_computes_changes_without_input_mutation(self):
        with tempfile.TemporaryDirectory() as temporary:
            root=Path(temporary);source=root/'synthetic.csv'
            d=pd.DataFrame(dict(unit_id=['a','b','a','b'],group=['G']*4,endpoint=['Wake']*4,
                value=[1.,2.,4.,6.],condition=['BL','BL','D1','D1']))
            d.to_csv(source,index=False);before=source.read_bytes()
            columns=list(d)
            cfg=dict(figure='Synthetic check',output=str(root/'new_run'),tasks=[
                dict(id='paired',kind='long_table',input=str(source),columns=columns,
                    string_columns=['unit_id','group','endpoint','condition'],comparisons=[]),
                dict(id='changes',kind='paired_change',from_task='paired',columns=columns,
                    string_columns=['unit_id','group','endpoint','condition'],keys=['unit_id','group','endpoint'],
                    a='D1',b='BL',summary_by=['group','endpoint'],comparisons=[])])
            path=root/'job.json';path.write_text(json.dumps(cfg),encoding='utf-8')
            result=run(path,'Synthetic check')
            self.assertEqual(result['changes']['values'].value.tolist(),[3.,4.])
            self.assertEqual(before,source.read_bytes())
            with self.assertRaises(FileExistsError):run(path,'Synthetic check')


if __name__=='__main__':
    unittest.main()
