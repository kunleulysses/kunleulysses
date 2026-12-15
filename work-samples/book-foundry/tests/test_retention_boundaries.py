"""Public workflow outcomes following cancellation and deletion."""

import unittest

from book_foundry.state import InvalidTransition, ProcessState, assert_transition


class RetentionBoundaryTests(unittest.TestCase):
    def test_queued_order_can_be_canceled_and_purged(self):
        assert_transition(ProcessState.PRODUCTION_QUEUED, ProcessState.CANCELED)
        assert_transition(ProcessState.CANCELED, ProcessState.CONTENT_DELETED)

    def test_canceled_order_has_only_one_remaining_transition(self):
        for target in ProcessState:
            if target != ProcessState.CONTENT_DELETED:
                with self.subTest(target=target), self.assertRaises(InvalidTransition):
                    assert_transition(ProcessState.CANCELED, target)

    def test_deleted_content_cannot_reenter_the_workflow(self):
        for target in ProcessState:
            with self.subTest(target=target), self.assertRaises(InvalidTransition):
                assert_transition(ProcessState.CONTENT_DELETED, target)


if __name__ == "__main__":
    unittest.main()
