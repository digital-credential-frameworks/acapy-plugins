from unittest import IsolatedAsyncioTestCase

from acapy_agent.tests import mock

from .. import _tracing as test_module


class TestTracing(IsolatedAsyncioTestCase):
    async def test_sync_trace_event(self):
        """ACA-Py 1.8: trace_event returns a float."""
        with mock.patch.object(
            test_module, "_trace_event", mock.MagicMock(return_value=1.5)
        ) as mock_trace:
            assert await test_module.trace_event({}, None, outcome="x") == 1.5
        mock_trace.assert_called_once_with({}, None, outcome="x")

    async def test_async_trace_event(self):
        """ACA-Py 1.9+: trace_event is a coroutine function."""
        with mock.patch.object(
            test_module, "_trace_event", mock.AsyncMock(return_value=1.5)
        ) as mock_trace:
            assert await test_module.trace_event({}, None, outcome="x") == 1.5
        mock_trace.assert_awaited_once_with({}, None, outcome="x")
