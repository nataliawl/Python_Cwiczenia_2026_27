import pytest
from random_queue import RandomQueue

class TestRandomQueue:
	@pytest.fixture(scope="class")
	def queue_for_test(self):
		stack = RandomQueue()
		stack.insert(1)
		stack.insert(2)
		stack.insert(3)
		return stack

	@pytest.fixture(scope="class")
	def queue_full(self):
		stack = RandomQueue(2)
		stack.insert(1)
		stack.insert(2)
		return stack

	def test_init(self):
		pytest.raises(ValueError, lambda: RandomQueue(-5))

	def test_is_empty(self, queue_for_test):
		queue = RandomQueue()
		assert queue_for_test.is_empty() == False
		assert queue.is_empty() == True

	def test_is_full(self, queue_for_test, queue_full):
		assert queue_for_test.is_full() == False
		assert queue_full.is_full() == True

	def test_push(self, queue_for_test, queue_full):
		pytest.raises(IndexError, lambda: queue_full.insert(1))
		queue_for_test.insert(4)
		assert queue_for_test.items[queue_for_test.n - 1] == 4

	def test_pop(self, queue_for_test):
		queue = RandomQueue()
		pytest.raises(IndexError, lambda: queue.remove())
		queue_for_test.remove()
		assert queue_for_test.items[queue_for_test.n] is None

	def test_clear(self, queue_for_test):
		queue_for_test.clear()
		assert queue_for_test.is_empty()
		for i in range(queue_for_test.size):
			assert queue_for_test.items[i] is None