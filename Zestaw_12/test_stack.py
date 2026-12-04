import pytest
from stack import Stack

class TestStack:
	@pytest.fixture(scope="class")
	def stack_for_test(self):
		stack = Stack()
		stack.push(1)
		stack.push(2)
		stack.push(3)
		return stack

	@pytest.fixture(scope="class")
	def stack_full(self):
		stack = Stack(2)
		stack.push(1)
		stack.push(2)
		return stack

	def test_init(self, stack_for_test):
		pytest.raises(ValueError, lambda: Stack(-5))

	def test_is_empty(self, stack_for_test):
		stack = Stack()
		assert stack_for_test.is_empty() == False
		assert stack.is_empty() == True

	def test_is_full(self, stack_for_test, stack_full):
		assert stack_for_test.is_full() == False
		assert stack_full.is_full() == True

	def test_push(self, stack_for_test, stack_full):
		pytest.raises(IndexError, lambda: stack_full.push(1))
		stack_for_test.push(4)
		assert stack_for_test.items[stack_for_test.n - 1] == 4

	def test_pop(self, stack_for_test):
		stack = Stack()
		pytest.raises(IndexError, lambda: stack.pop())
		stack_for_test.pop()
		assert stack_for_test.items[stack_for_test.n - 1] == 3
		assert stack_for_test.items[stack_for_test.n] is None


