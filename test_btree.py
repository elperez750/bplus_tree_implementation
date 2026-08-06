import random

import pytest

from btree import DoubleLinkedList, Node


def to_list(dll: DoubleLinkedList) -> list[int]:
    values = []
    current = dll.head
    while current is not None:
        values.append(current.data)
        current = current.next
    return values


def to_list_reverse(dll: DoubleLinkedList) -> list[int]:
    values = []
    current = dll.tail
    while current is not None:
        values.append(current.data)
        current = current.prev
    return values


def assert_links_consistent(dll: DoubleLinkedList) -> None:
    """Walk both directions and check prev/next pointers agree."""
    forward = to_list(dll)
    backward = to_list_reverse(dll)
    assert forward == list(reversed(backward))

    if dll.head is None:
        assert dll.tail is None
        return

    assert dll.head.prev is None
    assert dll.tail.next is None

    current = dll.head
    while current.next is not None:
        assert current.next.prev is current
        current = current.next
    assert current is dll.tail


def build_sorted(values: list[int]) -> DoubleLinkedList:
    dll = DoubleLinkedList()
    for value in values:
        dll.add_node(value)
    return dll


class TestAddNode:
    def test_empty_list_becomes_single_node(self):
        dll = DoubleLinkedList()
        dll.add_node(5)

        assert to_list(dll) == [5]
        assert dll.head is dll.tail
        assert dll.head.data == 5
        assert_links_consistent(dll)

    def test_inserts_in_sorted_order(self):
        dll = DoubleLinkedList()
        for value in [10, 1, 7, 3, 15]:
            dll.add_node(value)

        assert to_list(dll) == [1, 3, 7, 10, 15]
        assert_links_consistent(dll)

    def test_insert_at_beginning(self):
        dll = DoubleLinkedList()
        dll.add_node(10)
        dll.add_node(1)

        assert to_list(dll) == [1, 10]
        assert dll.head.data == 1
        assert dll.tail.data == 10
        assert_links_consistent(dll)

    def test_insert_at_end(self):
        dll = DoubleLinkedList()
        dll.add_node(1)
        dll.add_node(10)

        assert to_list(dll) == [1, 10]
        assert dll.head.data == 1
        assert dll.tail.data == 10
        assert_links_consistent(dll)

    def test_insert_in_middle(self):
        dll = DoubleLinkedList()
        dll.add_node(1)
        dll.add_node(10)
        dll.add_node(5)

        assert to_list(dll) == [1, 5, 10]
        assert_links_consistent(dll)

    def test_allows_duplicates(self):
        dll = DoubleLinkedList()
        for value in [2, 2, 2]:
            dll.add_node(value)

        assert to_list(dll) == [2, 2, 2]
        assert_links_consistent(dll)


class TestDeleteAllInstances:
    def test_delete_missing_value_leaves_list_unchanged(self):
        dll = DoubleLinkedList()
        for value in [1, 2, 3]:
            dll.add_node(value)

        dll.delete_all_instances(99)

        assert to_list(dll) == [1, 2, 3]
        assert_links_consistent(dll)

    def test_delete_single_middle_value(self):
        dll = DoubleLinkedList()
        for value in [1, 2, 3]:
            dll.add_node(value)

        dll.delete_all_instances(2)

        assert to_list(dll) == [1, 3]
        assert dll.head.data == 1
        assert dll.tail.data == 3
        assert_links_consistent(dll)

    def test_delete_head(self):
        dll = DoubleLinkedList()
        for value in [1, 2, 3]:
            dll.add_node(value)

        dll.delete_all_instances(1)

        assert to_list(dll) == [2, 3]
        assert dll.head.data == 2
        assert dll.head.prev is None
        assert_links_consistent(dll)

    def test_delete_tail(self):
        dll = DoubleLinkedList()
        for value in [1, 2, 3]:
            dll.add_node(value)

        dll.delete_all_instances(3)

        assert to_list(dll) == [1, 2]
        assert dll.tail.data == 2
        assert dll.tail.next is None
        assert_links_consistent(dll)

    def test_delete_all_duplicates(self):
        dll = DoubleLinkedList()
        for value in [1, 2, 2, 2, 3]:
            dll.add_node(value)

        dll.delete_all_instances(2)

        assert to_list(dll) == [1, 3]
        assert_links_consistent(dll)

    def test_delete_only_node(self):
        dll = DoubleLinkedList()
        dll.add_node(7)

        dll.delete_all_instances(7)

        assert to_list(dll) == []
        assert dll.head is None
        assert dll.tail is None

    def test_delete_on_empty_list_is_safe(self):
        dll = DoubleLinkedList()
        dll.delete_all_instances(1)

        assert to_list(dll) == []
        assert dll.head is None
        assert dll.tail is None


class TestDisplay:
    def test_display_prints_values(self, capsys):
        dll = DoubleLinkedList()
        for value in [1, 2, 3]:
            dll.add_node(value)

        dll.display()
        captured = capsys.readouterr()
        assert captured.out == "1, 2, 3, "


class TestNode:
    def test_node_defaults(self):
        node = Node(42)
        assert node.data == 42
        assert node.next is None
        assert node.prev is None


class TestAddNodeRigorous:
    def test_insert_new_minimum_into_longer_list(self):
        """Regression: head insert must work when len >= 3, not only when len == 1."""
        dll = build_sorted([5, 10, 15])
        dll.add_node(1)

        assert to_list(dll) == [1, 5, 10, 15]
        assert dll.head.data == 1
        assert_links_consistent(dll)

    def test_insert_new_maximum_into_longer_list(self):
        dll = build_sorted([1, 5, 10])
        dll.add_node(99)

        assert to_list(dll) == [1, 5, 10, 99]
        assert dll.tail.data == 99
        assert_links_consistent(dll)

    def test_descending_insertion_order_stays_sorted(self):
        dll = build_sorted([9, 8, 7, 6, 5, 4, 3, 2, 1])

        assert to_list(dll) == [1, 2, 3, 4, 5, 6, 7, 8, 9]
        assert_links_consistent(dll)

    def test_already_sorted_insertion_order(self):
        values = list(range(20))
        dll = build_sorted(values)

        assert to_list(dll) == values
        assert_links_consistent(dll)

    def test_negatives_and_zero(self):
        dll = build_sorted([0, -3, 4, -1, 2, -10])

        assert to_list(dll) == [-10, -3, -1, 0, 2, 4]
        assert_links_consistent(dll)

    def test_duplicate_block_grows_in_place(self):
        dll = build_sorted([1, 3, 3, 3, 5])
        dll.add_node(3)

        assert to_list(dll) == [1, 3, 3, 3, 3, 5]
        assert_links_consistent(dll)

    def test_all_equal_values_remain_linked(self):
        dll = build_sorted([7] * 10)

        assert to_list(dll) == [7] * 10
        assert dll.head.data == 7
        assert dll.tail.data == 7
        assert_links_consistent(dll)

    @pytest.mark.parametrize(
        "values",
        [
            [1, 2],
            [2, 1],
            [-5, -5],
            [100, -100, 0],
            [3, 1, 2, 1, 3, 2],
        ],
    )
    def test_parametrized_orders_match_sorted(self, values):
        dll = build_sorted(values)

        assert to_list(dll) == sorted(values)
        assert_links_consistent(dll)

    def test_many_random_inserts_stay_sorted(self):
        rng = random.Random(42)
        values = [rng.randint(-50, 50) for _ in range(100)]
        dll = build_sorted(values)

        assert to_list(dll) == sorted(values)
        assert_links_consistent(dll)


class TestDeleteAllInstancesRigorous:
    def test_delete_run_of_duplicate_heads(self):
        dll = build_sorted([1, 1, 1, 2, 3])
        dll.delete_all_instances(1)

        assert to_list(dll) == [2, 3]
        assert dll.head.data == 2
        assert dll.head.prev is None
        assert_links_consistent(dll)

    def test_delete_run_of_duplicate_tails(self):
        dll = build_sorted([1, 2, 3, 3, 3])
        dll.delete_all_instances(3)

        assert to_list(dll) == [1, 2]
        assert dll.tail.data == 2
        assert dll.tail.next is None
        assert_links_consistent(dll)

    def test_delete_entire_list_when_all_values_match(self):
        dll = build_sorted([4, 4, 4, 4])
        dll.delete_all_instances(4)

        assert to_list(dll) == []
        assert dll.head is None
        assert dll.tail is None

    def test_delete_every_other_value_via_repeated_calls(self):
        dll = build_sorted([1, 2, 3, 4, 5, 6])
        for value in [1, 3, 5]:
            dll.delete_all_instances(value)

        assert to_list(dll) == [2, 4, 6]
        assert_links_consistent(dll)

    def test_delete_from_two_node_list_each_side(self):
        dll = build_sorted([1, 2])
        dll.delete_all_instances(1)
        assert to_list(dll) == [2]
        assert dll.head is dll.tail
        assert_links_consistent(dll)

        dll.delete_all_instances(2)
        assert to_list(dll) == []
        assert dll.head is None
        assert dll.tail is None

    def test_delete_then_reuse_list(self):
        dll = build_sorted([1, 2, 3])
        dll.delete_all_instances(2)
        dll.add_node(0)
        dll.add_node(9)
        dll.delete_all_instances(1)

        assert to_list(dll) == [0, 3, 9]
        assert_links_consistent(dll)

    def test_delete_all_then_add_again(self):
        dll = build_sorted([5, 5, 5])
        dll.delete_all_instances(5)
        dll.add_node(8)
        dll.add_node(2)

        assert to_list(dll) == [2, 8]
        assert_links_consistent(dll)

    def test_delete_value_that_appears_only_once_among_duplicates(self):
        dll = build_sorted([1, 1, 2, 3, 3])
        dll.delete_all_instances(2)

        assert to_list(dll) == [1, 1, 3, 3]
        assert_links_consistent(dll)

    def test_interleaved_add_and_delete_stress(self):
        rng = random.Random(7)
        mirror: list[int] = []
        dll = DoubleLinkedList()

        for _ in range(80):
            if not mirror or rng.random() < 0.6:
                value = rng.randint(-10, 10)
                dll.add_node(value)
                mirror.append(value)
                mirror.sort()
            else:
                value = rng.choice(mirror)
                dll.delete_all_instances(value)
                mirror = [item for item in mirror if item != value]

            assert to_list(dll) == mirror
            assert_links_consistent(dll)


class TestInvariants:
    def test_head_tail_agree_after_mixed_ops(self):
        dll = build_sorted([10, -2, 5, 5, 0, 7])
        dll.delete_all_instances(5)
        dll.add_node(-100)
        dll.delete_all_instances(10)
        dll.add_node(100)

        values = to_list(dll)
        assert values == sorted(values)
        assert values[0] == dll.head.data
        assert values[-1] == dll.tail.data
        assert_links_consistent(dll)

    def test_forward_and_backward_lengths_match(self):
        dll = build_sorted([3, 1, 4, 1, 5, 9, 2, 6])
        assert len(to_list(dll)) == len(to_list_reverse(dll))
        assert_links_consistent(dll)
