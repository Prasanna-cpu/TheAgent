from django.contrib.admin import actions

from documents.models import Document
from django.db.models import Q
from langchain_core.tools import tool
from langchain_core.runnables import RunnableConfig
from mypermit import permit_client
from asgiref.sync import async_to_sync

permit = permit_client
#%%


@tool
def get_document(document_id: int, config: RunnableConfig):
    """
    Get Details of Doc
    :param config:
    :param document_id:
    :return:
    """
    configurable = config.get("configurable", {})
    metadata = config.get("metadata", {})
    user_id = configurable.get("user_id") or metadata.get("user_id")

    if user_id is None:
        raise Exception("User not logged in")

    has_perms = async_to_sync(permit.check)(f"{user_id}", "read", "document")
    if not has_perms:
        raise Exception("You do not have permission to get individual documents.")

    try:
        obj = Document.objects.get(id=document_id, active=True, owner_id=user_id)

    except Document.DoesNotExist:
        return {"error": "Document not found"}
    except:
        raise Exception("Invalid Request")
    response_data = {
        "id": obj.id,
        "title": obj.title
    }
    return response_data


@tool
def list_documents(config: RunnableConfig):
    """
    Get Docs for Current User
    :return:
    """

    limit = 5
    print(config)
    configurable = config.get("configurable", {})
    metadata = config.get("metadata", {})
    user_id = configurable.get("user_id") or metadata.get("user_id")

    has_perms = async_to_sync(permit.check)(f"{user_id}", "read", "document")
    if not has_perms:
        raise Exception("You do not have permission to list all documents.")

    qs = Document.objects.filter(owner_id = user_id, active = True).order_by("-created_at")
    response_data = []
    for obj in qs[:limit]:
        response_data.append({
            "id": obj.id,
            "title": obj.title
        })

    return response_data

@tool
def create_document(title:str, content:str, config:RunnableConfig):
    """
    Create a new doc
    :param title:
    :param content:
    :param config:
    :return:
    """

    configurable = config.get("configurable") or config.get("metadata")
    user_id = configurable.get("user_id")
    if user_id is None:
        raise Exception("Invalid request for user")

    has_perms = async_to_sync(permit.check)(f"{user_id}", "create", "document")
    if not has_perms:
        raise Exception("You do not have permission to create individual documents.")

    obj = Document.objects.create(title=title, content=content, owner_id=user_id)
    response_data = {
        "id" : obj.id,
        "title" : obj.title,
        "content" : obj.content,
        "created_at" : obj.created_at
    }
    return response_data

@tool
def delete_document(document_id:int, config:RunnableConfig):
    """
    Delete the document
    :param document_id:
    :param config:
    :return:
    """

    configurable = config.get("configurable") or config.get("metadata")
    user_id = configurable.get("user_id")
    if user_id is None:
        raise Exception("Invalid request for user")

    has_perms = async_to_sync(permit.check)(f"{user_id}", "delete", "document")
    if not has_perms:
        raise Exception("You do not have permission to delete individual documents.")

    doc = Document.objects.filter(id=document_id, owner_id=user_id).first()
    if doc is None:
        return {"message" : "Document not found", "success" : True}

    doc.delete()
    return {"success": True, "message": "Document found and deleted"}

@tool
def update_document(document_id:int, config:RunnableConfig, title:str, content:str):
    """
    Update document
    :param document_id:
    :param config:
    :param title:
    :param content:
    :return:
    """
    configurable = config.get("configurable") or config.get("metadata")
    user_id = configurable.get("user_id")
    if user_id is None:
        raise Exception("Invalid request for user")

    has_perms = async_to_sync(permit.check)(f"{user_id}", "update", "document")
    if not has_perms:
        raise Exception("You do not have permission to update individual documents.")

    try:
        obj = Document.objects.get(id=document_id, owner_id=user_id, active=True)
    except Document.DoesNotExist:
        return {"error": "Document not found"}
    except:
        raise Exception("Invalid Request")

    if title is not None:
        obj.title = title
    if content is not None:
        obj.content = content
    if title or content:
        obj.save()
    return {"success": True, "message": "Document updated", "title" : obj.title, "content" : obj.content}

@tool
def search_query_documents(query:str, config:RunnableConfig, limit:int = 5):

    """
    Search Document
    :param limit:
    :param query:
    :param config:
    :return:
    """

    configurable = config.get("configurable") or config.get("metadata")
    user_id = configurable.get("user_id")

    default_lookups = {
        "owner_id": user_id,
        "active": True
    }

    has_perms = async_to_sync(permit.check)(f"{user_id}", "read", "document")
    if not has_perms:
        raise Exception("You do not have permission to do search the documents.")

    qs = (Document.objects.filter(**default_lookups).filter(
        Q(title__icontains=query) | Q(content__icontains=query)
    ).order_by("-created_at"))
    response_data = []
    for obj in qs[:limit]:
        # serialize our django data into python dicts
        # django rest framework
        # django ninja
        # django model_to_dict
        # pydantic
        response_data.append(
            {
                "id": obj.id,
                "title": obj.title
            }
        )
    return response_data





document_tools = [list_documents, get_document, create_document, delete_document, update_document, update_document, search_query_documents]




