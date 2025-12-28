from django.shortcuts import render
from django.http import HttpResponse , JsonResponse
from .models import Post
import json
from django.views.decorators.csrf import csrf_exempt #ca c'est a cause de postman 

# le fichier views c'est pour les fonctions qu'on va relier a des url plus tard .
#ne pas oublier de faire les migrations 
def hello(request):
    return HttpResponse("Hello Assia 👋")

@csrf_exempt
def posts_lists (request):
    if request.method == "GET":
        try:
          posts= Post.objects.all()
          data = [{"id":post.id,"titre ":post.titre,"auteur":post.auteur} for post in posts]
          return JsonResponse (data,safe=False)
        except Exception as e:
            return JsonResponse({"error": str(e)}, status=500)
    
    elif request.method == "POST":
        body = json.loads(request.body) #il va transformer la reponse json en dictionnaire
        post = Post.objects.create(titre=body["titre"], auteur=body["auteur"]) #ici on update notre models 
        return JsonResponse({"message": "Post créé", "id": post.id}) #renvoie une confirmation avec l’ID du post créé
    
@csrf_exempt         
def post_avecid (request,id) :
    if request.method == "GET":
        try:
          post= Post.objects.get(id=id)   
          data = {"id":post.id,"titre ":post.titre,"auteur":post.auteur}
          return JsonResponse (data)
        except Post.DoesNotExist:
            return JsonResponse(
                {"error": "Post introuvable"},
                status=404
            )
    elif request.method == "DELETE" :
        try : 
          post=Post.objects.get(id=id)
          post.delete()
          return JsonResponse ({"message": f"Post {id} supprimé"})
        except Post.DoesNotExist:
            return JsonResponse({"error": "Post non trouvé"}, status=404)
        except Exception as e:
            return JsonResponse({"error": str(e)}, status=500)
    elif request.method == "PUT" :
        try :
          post=Post.objects.get(id=id)
          body=json.loads(request.body)
          post.titre =body["titre"]
          post.auteur=body["auteur"]
          post.save()
          return JsonResponse({"message": "Post modifier", "id": post.id})
        except Post.DoesNotExist:
            return JsonResponse({"error": "Post non trouvé"}, status=404)
        except Exception as e:
            return JsonResponse({"error": str(e)}, status=500)
    elif request.method =="PATCH" :
        try:
         post = Post.objects.get(id=id)
         body = json.loads(request.body)
         if "titre" in body:
            post.titre = body["titre"]
         if "auteur" in body:
            post.auteur = body["auteur"]
         post.save()
         return JsonResponse({"message": f"Post {id} partiellement mis à jour"})
        except Exception as e:
         return JsonResponse({"error": str(e)}, status=500)
        

#il ya possibilite d'utiliser des serializer ca serait biien de l'ajouter dans le projet DZstagiaiare 
