#! /usr/bin/env python3

"""
Test of the HMF expression helper
"""

import logging
import os
import re
import unittest
from configparser import ConfigParser
from shutil import copy
from djerba.core.loaders import helper_loader
from djerba.core.workspace import workspace
from hmf_djerba.helpers.hmf.expression_helper.helper import main as helper_main
from hmf_djerba.plugins.plugin_tester_hmf import PluginTesterHMF
from hmf_djerba.util.environment import hmf_directory_finder


class TestExpressionHelper(PluginTesterHMF):

    INI_NAME = 'expression_helper.ini'
    INI_NAME_MINIMAL = 'expression_helper_minimal.ini'
    INI_NAME_EXPECTED = 'expression_helper_expected.ini'
    HELPER_NAME = 'hmf.expression_helper'
    PYTHON_VERSION = 'python3.13'

    # Note: The test data on Bitbucket contains an empty JSON file with this name,
    # for compatibility with PluginTesterHMF
    JSON_NAME = 'expression_helper.json'
    
    def setUp(self):
        super().setUp()
        self.data_dir = os.path.join(self.test_dir, 'helpers', 'expression_helper')

    def testConfigure(self):
        tmp_dir = self.get_tmp_dir() # inherited from TestBase
        work_dir = os.path.join(tmp_dir, self.WORK_NAME)
        os.mkdir(work_dir)
        sample_info_path = os.path.join(self.data_dir, 'sample_info.json')
        copy(sample_info_path, work_dir)
        # helper expects this file to be present, even though we configure input manually
        provenance_subset_path = os.path.join(self.data_dir, 'provenance_subset.tsv.gz')
        copy(provenance_subset_path, work_dir)
        ws = workspace(work_dir)
        loader = helper_loader(logging.ERROR)
        cp = ConfigParser()
        cp.read(os.path.join(self.data_dir, self.INI_NAME_MINIMAL))
        # load the helper and run its 'configure' method
        configured = loader.load(self.HELPER_NAME, ws).configure(cp)
        expected = ConfigParser()
        expected.read(os.path.join(self.data_dir, self.INI_NAME_EXPECTED))
        tcga_enscon = configured.get('hmf.expression_helper', 'tcga_enscon')
        expr = 'hmf/expression_helper/ensembl_conversion_hg38_v23.txt$'
        self.assertTrue(re.search(expr, tcga_enscon))
        self.assertTrue(os.path.exists(tcga_enscon))
        configured.set('hmf.expression_helper', 'tcga_enscon', 'PLACEHOLDER')
        self.assertEqual(configured, expected)

    def testExtract(self):
        # construct the input paths
        hmf_djerba_root = hmf_directory_finder().get_hmf_root_dir()
        enscon_path = os.path.join(hmf_djerba_root, 'lib', self.PYTHON_VERSION,
                                   'site-packages', 'hmf_djerba', 'helpers', 'hmf',
                                   'expression_helper', 'ensemble_conversion_hg38.txt')
        rsem_path = os.path.join(self.data_dir, 'BTC-0124-03-LB03-01.isf.gene_data.csv')
        mapping = {
            'ENSCON_PATH': enscon_path,
            'RSEM_PATH': rsem_path
        }
        input_dir, work_dir = self.writeTestFiles(self.data_dir, mapping)
        ws = workspace(work_dir)
        loader = helper_loader(logging.ERROR)
        cp = ConfigParser()
        cp.read(os.path.join(input_dir, self.INI_NAME))
        # check the Python version is up to date
        enscon = cp.get('hmf.expression_helper', 'enscon')
        if not os.path.exists(enscon):
            msg = "Ensembl conversion file '{0}' does not exist; ".format(enscon)+\
                "check PYTHON_VERSION variable in TestExpressionHelper"
            raise RuntimeError(msg)
        # TCGA Ensembl conversion file is not in the test data INI; take it from the source directory
        helper_dir = os.path.dirname(os.path.dirname(os.path.realpath(__file__))) # go 2 directories up
        tcga_enscon = os.path.join(helper_dir, helper_main.TCGA_ENSCON_DEFAULT)
        cp.set(self.HELPER_NAME, helper_main.TCGA_ENSCON_KEY, tcga_enscon)
        # load the helper and run its 'extract' method
        loader.load(self.HELPER_NAME, ws).extract(cp)
        expected = {
            'data_expression_percentile_comparison.txt': 'c01380a010ce032d4c10127ec242bf9c',
            'data_expression_percentile_tcga.json': 'c6a8be32e4ea37725f60f40db6d94870',
            'data_expression_percentile_tcga.txt': 'be451434649ae7bdb59ac785be59c4ff',
            'data_expression_zscores_comparison.txt': 'bef2fcd22d4ed1fe057c0b7794048beb',
            'data_expression_zscores_tcga.txt': '60ac35db6b02caa975da68e5c4606154'
        }
        for name in expected:
            out_path = os.path.join(work_dir, name)
            self.assertTrue(os.path.exists(out_path))
            self.assertEqual(self.getMD5(out_path), expected[name])

if __name__ == '__main__':
    unittest.main()
