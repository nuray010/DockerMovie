from rest_framework.pagination import PageNumberPagination


class CategoryListAPIViewPagination(PageNumberPagination):
    page_size = 4

class MovieListAPIViewPagination(PageNumberPagination):
    page_size = 5

class GenreListAPIViewPagination(PageNumberPagination):
    page_size = 6

