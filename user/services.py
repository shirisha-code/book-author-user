from .models import User
from .serializers import UserSerializer


class UserService:
    def saveUser(data: User):
        data.save()
        return data
    
    def getUserById(id: int):
        user = User.objects.get(id = id)
        return user
    
    def getAllUsers():
        usersList = list(User.objects.all())
        return usersList
    
    def updateUser(user: User, data: any):
        userSerializer = UserSerializer(user, data = data)
        if userSerializer.is_valid():
            return userSerializer.save()
        
    def deleteUser(id: int):
        user = User.objects.get(id = id)
        user.delete()
