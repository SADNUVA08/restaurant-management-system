from unittest.mock import MagicMock

import pytest

import customer_operations


@pytest.fixture
def mock_database(monkeypatch):
    connection = MagicMock()
    cursor = MagicMock()

    connection.cursor.return_value = cursor

    monkeypatch.setattr(
        customer_operations,
        "get_connection",
        lambda: connection,
    )

    return connection, cursor


def test_get_all_customers(mock_database):
    connection, cursor = mock_database

    expected_customers = [
        (1, "Sadman Mondal", "sadman@gmail.com", "123456789")
    ]

    cursor.fetchall.return_value = expected_customers

    result = customer_operations.get_all_customers()

    assert result == expected_customers
    cursor.execute.assert_called_once_with(
        "SELECT * FROM customers ORDER BY customer_id"
    )
    connection.close.assert_called_once()


def test_add_customer(mock_database):
    connection, cursor = mock_database

    cursor.lastrowid = 7

    result = customer_operations.add_customer(
        "Test Customer",
        "test@example.com",
        "12345678",
    )

    assert result == 7
    connection.commit.assert_called_once()
    cursor.close.assert_called_once()


def test_update_customer(mock_database):
    connection, cursor = mock_database

    cursor.rowcount = 1

    result = customer_operations.update_customer(
        "7",
        "Updated Customer",
        "updated@example.com",
        "12345678",
    )

    assert result is True
    connection.commit.assert_called_once()


def test_delete_customer(mock_database):
    connection, cursor = mock_database

    cursor.rowcount = 1

    result = customer_operations.delete_customer("7")

    assert result is True
    connection.commit.assert_called_once()
    cursor.close.assert_called_once()

