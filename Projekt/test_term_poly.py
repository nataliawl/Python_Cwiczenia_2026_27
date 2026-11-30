import pytest
from term import Term
from poly import Poly


class TestTerm:
	@pytest.fixture(scope="class")
	def termA(self):
		return Term(1,2)

	@pytest.fixture(scope="class")
	def termB(self):
		return Term(2, 2)

	@pytest.fixture(scope="class")
	def termC(self):
		return Term(1, 2)

	def test_str(self, termA):
		assert str(termA) == "(1, 2)"

	def test_repr(self, termA):
		assert repr(termA) == "Term(1, 2)"

	def test_eq(self, termA, termB, termC):
		assert (termA == termB) == False
		assert (termA == termC) == True

	def test_neq(self, termA, termB, termC):
		assert (termA != termB) == True
		assert (termA != termC) == False

class TestPoly:
	pass
