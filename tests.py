import pytest
from main import BooksCollector


class TestBooksCollector:

    @pytest.mark.parametrize('name', ['A', 'A' * 40])
    def test_add_new_book_valid_length(self, name):
        collector = BooksCollector()
        collector.add_new_book(name)
        assert name in collector.get_books_genre()

    @pytest.mark.parametrize('name', ['', 'A' * 41])
    def test_add_new_book_invalid_length(self, name):
        collector = BooksCollector()
        collector.add_new_book(name)
        assert name not in collector.get_books_genre()
    
    @pytest.mark.parametrize('name, genre',
    [
    ('Гарри Поттер', 'Фантастика'),
    ('Шерлок Холмс', 'Детективы')
    ])
    def test_set_book_genre_valid(self, name, genre):
        collector = BooksCollector()
        collector.add_new_book(name)
        collector.set_book_genre(name, genre)
        assert collector.get_book_genre(name) == genre

    def test_set_book_genre_invalid_genre(self):
        collector = BooksCollector()
        collector.add_new_book('Гарри Поттер')
        collector.set_book_genre('Гарри Поттер', 'Роман')
        assert collector.get_book_genre('Гарри Поттер') == ''

    def test_get_book_genre_returns_valid_genre(self):
        collector = BooksCollector()
        collector.add_new_book('Гарри Поттер')
        collector.set_book_genre('Гарри Поттер', 'Фантастика')
        assert collector.get_book_genre('Гарри Поттер') == 'Фантастика'

    def test_get_books_with_specific_genre_return_valid_books(self):
        collector = BooksCollector()
        collector.add_new_book('Гарри Поттер')
        collector.set_book_genre('Гарри Поттер', 'Фантастика')
        result = collector.get_books_with_specific_genre('Фантастика')
        assert 'Гарри Поттер' in result

    def test_get_books_genre_returns_dictionary(self):
        collector = BooksCollector()
        collector.add_new_book('Гарри Поттер')
        collector.set_book_genre('Гарри Поттер', 'Фантастика')
        assert collector.get_books_genre() == {'Гарри Поттер': 'Фантастика'}    

    def test_get_books_for_children_valid_genre(self):
        collector = BooksCollector()
        collector.add_new_book('Гарри Поттер')
        collector.set_book_genre('Гарри Поттер', 'Фантастика')
        result = collector.get_books_for_children()
        assert 'Гарри Поттер' in result

    def test_get_books_for_children_genre_age_rating(self):
        collector = BooksCollector()
        collector.add_new_book('Человек-невидимка')
        collector.set_book_genre('Человек-невидимка', 'Ужасы')
        result = collector.get_books_for_children()
        assert result == []

    def test_add_book_in_favorites_valid(self):
        collector = BooksCollector()
        collector.add_new_book('Гарри Поттер')
        collector.add_book_in_favorites('Гарри Поттер')
        assert 'Гарри Поттер' in collector.get_list_of_favorites_books()

    def test_delete_book_from_favorites(self):
        collector = BooksCollector()
        collector.add_new_book('Гарри Поттер')
        collector.add_book_in_favorites('Гарри Поттер')
        collector.delete_book_from_favorites('Гарри Поттер')
        assert 'Гарри Поттер' not in collector.get_list_of_favorites_books()

    def test_get_list_of_favorites_books_returns_list(self):
        collector = BooksCollector()
        collector.add_new_book('Гарри Поттер')
        collector.add_book_in_favorites('Гарри Поттер')
        result = collector.get_list_of_favorites_books()
        assert 'Гарри Поттер' in result