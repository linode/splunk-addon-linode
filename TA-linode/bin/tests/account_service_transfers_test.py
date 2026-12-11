"""Handler for Linode Account Service Transfers"""

import unittest

from .fixtures_util import request_fixture_override, MockHelper

from ..ta_linode_util import AccountServiceTransfersHandler, BaseLinodeEventLogger


class TestAccountServiceTransfers(unittest.TestCase):
    """Test Account Service Transfer event collectors"""

    @staticmethod
    def test_account_service_transfers():
        """Test that service transfers are collected and filtered correctly"""

        handler = AccountServiceTransfersHandler(helper=MockHelper(), fixture_mode=True)
        request_fixture_override(handler)

        collect_time = BaseLinodeEventLogger._parse_time('2016-01-01T00:01:01')
        events = handler.fetch_data(collect_time)
        assert len(events) == 2
        assert events[0]['token'] == '[REDACTED]'
        assert events[1]['token'] == '[REDACTED]'

        collect_time = BaseLinodeEventLogger._parse_time('2018-01-01T00:01:01')
        events = handler.fetch_data(collect_time)
        assert len(events) == 1
        assert events[0]['token'] == '[REDACTED]'

        collect_time = BaseLinodeEventLogger._parse_time('2020-01-01T00:01:01')
        events = handler.fetch_data(collect_time)
        assert len(events) == 0
