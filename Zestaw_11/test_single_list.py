import pytest
from single_list import SingleList
from node import Node

class TestSingleList:
	def test_insert_head(self):
		slist = SingleList()
		slist.insert_head(Node(11))
		assert slist.head == Node(11)

	def test_remove_tail(self):
		slist = SingleList()
		pytest.raises(ValueError, lambda: slist.remove_tail())
		slist.insert_head(Node(11))
		slist.insert_head(Node(22))
		slist.insert_tail(Node(33))

		old_tail = slist.remove_tail()
		assert old_tail == Node(33)
		assert slist.tail == Node(11)

		one_list = SingleList()
		one_list.insert_head(Node(11))
		one_list_tail = one_list.remove_tail()
		assert one_list_tail == Node(11)
		assert one_list.head is None and one_list.tail is None

	def test_clear(self):
		slist = SingleList()
		slist.insert_head(Node(11))
		slist.insert_head(Node(22))
		slist.clear()
		assert slist.head is None
		assert slist.tail is None
		assert slist.count() == 0

	def test_join(self):
		slist = SingleList() #[1, 2, 3]
		slist.insert_head(Node(3))
		slist.insert_head(Node(2))
		slist.insert_head(Node(1))

		olist = SingleList() # [4, 5, 6]
		olist.insert_head(Node(6))
		olist.insert_head(Node(5))
		olist.insert_head(Node(4))

		slist.join(olist)
		assert slist.head == Node(1)
		assert slist.tail == Node(6)
		assert slist.count() == 6

		assert olist.count() == 0
		assert olist.head is None
		assert olist.tail is None
