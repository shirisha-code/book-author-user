from author.models import Author
from author.serializers import AuthorSerializer
from django.core.exceptions import ObjectDoesNotExist


class AuthorService:
    def saveAuthor(data: Author):
        data.save()
        return data

    def getAuthorById(id: int):
        try:
            author = Author.objects.get(id=id)
            return author
        except Author.DoesNotExist:
            raise ObjectDoesNotExist(f'Author with Id {id} doesnt exist')


    def getAllAuthors():
        authorsList = list(Author.objects.all())
        return authorsList

    def updateAuthor(author: Author, data: any):
        authorSeraliser = AuthorSerializer(author, data = data)
        if authorSeraliser.is_valid():
            return authorSeraliser.save()

    def deleteAuthor(id: int):
        author = Author.objects.get(id = id)
        author.delete()