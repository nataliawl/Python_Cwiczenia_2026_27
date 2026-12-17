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

	@pytest.fixture
	def polyA(self):
		polyA = Poly([Term(3, 3), Term(2, 2), Term(1, 1)])
		return polyA

	@pytest.fixture
	def polyB(self):
		polyB = Poly()
		polyB.add_term(Term(5, 5))
		polyB.add_term(Term(4, 4))
		polyB.add_term(Term(3, 3))
		polyB.add_term(Term(2, 2))
		polyB.add_term(Term(1, 1))
		return polyB

	@pytest.fixture
	def polyA_clone(self):
		return Poly([Term(3, 3), Term(2, 2), Term(1, 1)])

	@pytest.fixture
	def polyA_minus(self):
		return Poly([Term(-3, 3), Term(-2, 2), Term(1, 1)])

	def test_init(self, polyA, polyB):
		assert polyA.length == 3
		assert polyA.head.value == 3
		assert polyA.tail.value == 1
		assert polyA.degree == 3

	def test_add_term(self, polyB):
		assert polyB.length == 5
		assert polyB.head.value == 5
		assert polyB.tail.value == 1
		assert polyB.degree == 5
		pytest.raises(TypeError, lambda: polyB.add_term())

		polyB.add_term(Term(5, 5))
		assert polyB.length == 5
		assert polyB.head.value == 10
		assert polyB.tail.value == 1
		assert polyB.degree == 5

	def test_del_term(self, polyA):
		polyA.del_term(2)
		print(str(polyA))
		assert polyA.length == 2
		assert polyA.head.value == 3
		assert polyA.tail.value == 1
		assert polyA.degree == 3

		polyA.del_term(3)
		assert polyA.length == 1
		assert polyA.head.value == 1
		assert polyA.tail.value == 1
		assert polyA.degree == 1

		empty_poly = Poly()
		pytest.raises(ValueError, lambda: empty_poly.del_term(2))
		pytest.raises(ValueError, lambda: polyA.del_term(2))


	def test_if_degree(self, polyA):
		assert polyA.if_degree(1) == True
		assert polyA.if_degree(4) == False

	def test_str(self, polyA, polyA_minus):
		assert str(polyA) == "3x^3 + 2x^2 + 1x^1"
		assert str(polyA_minus) == "-3x^3 - 2x^2 + 1x^1"

	def test_repr(self, polyA):
		assert repr(polyA) == "Poly([Term(3, 3), Term(2, 2), Term(1, 1)])"

	def test_empty(self, polyA):
		empty_poly = Poly()
		assert empty_poly.empty() == True
		assert polyA.empty() == False

	def test_degree(self, polyA):
		empty_poly = Poly()
		assert empty_poly.degree == 0
		assert polyA.degree == 3

	def test_clear(self):
		clear_poly = Poly()
		clear_poly.add_term(Term(3, 3))
		clear_poly.add_term(Term(2, 2))
		clear_poly.clear()
		assert clear_poly.length == 0
		assert clear_poly.head is None
		assert clear_poly.tail is None
		assert clear_poly.degree == 0

	def test_getitem(self, polyA):
		empty_poly = Poly()
		assert polyA[2] == 2
		assert empty_poly[0] == 0
		assert polyA[0] == 0

	def test_add(self, polyA, polyB):
		polyAB = polyA + polyB
		assert str(polyAB) == "5x^5 + 4x^4 + 6x^3 + 4x^2 + 2x^1"
		pytest.raises(TypeError, lambda: polyAB + Term(3, 3))

	def test_sub(self, polyA, polyB):
		polyAB = polyA - polyB
		polyBA = polyB - polyA
		assert str(polyAB) == "-5x^5 - 4x^4"
		assert str(polyBA) == "5x^5 + 4x^4"
		pytest.raises(TypeError, lambda: polyAB - Term(3, 3))

	def test_mul(self, polyA, polyB):
		empty_poly = Poly()
		polyAB = polyA * polyB
		assert str(polyAB) == "15x^8 + 22x^7 + 22x^6 + 16x^5 + 10x^4 + 4x^3 + 1x^2"
		assert (empty_poly * polyA) == empty_poly
		pytest.raises(TypeError, lambda: polyAB * Term(3, 3))

	def test_horner(self, polyA, polyB):
		assert polyA.horner(1) == 6
		assert polyB.horner(2) == 258

	def test_eq(self, polyA, polyB, polyA_clone):
		assert (polyA == polyB) == False
		assert (polyA == polyA_clone) == True

	def test_neq(self, polyA, polyB, polyA_clone):
		assert (polyA != polyB) == True
		assert (polyA != polyA_clone) == False

	def test_iter(self, polyA):
		iter_A = iter(polyA)
		assert next(iter_A) == Poly([Term(3, 3)])
		assert next(iter_A) == Poly([Term(2, 2)])
		assert next(iter_A) == Poly([Term(1, 1)])
		pytest.raises(StopIteration, lambda: next(iter_A))

		iter_AA = iter(polyA)
		pom_poly = Poly()
		for poly in iter_AA:
			pom_poly = pom_poly + poly

		assert pom_poly == polyA






