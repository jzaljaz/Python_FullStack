from rest_framework.permissions import BasePermission



class IsOrganizerOrReadOnly(BasePermission):
    # for creating a new record
    # cond1: user.is_authenticated means if user is logged in
    # cond2: user.role=="organizer" means if the requested user is organizer
    # if both conditions are true the user can create a new event record
    def has_permission(self,request,view):
        if request.method=='GET':
            return True
        else: #for creating event
            return request.user.is_authenticated and request.user.role=="organizer"

    #for deleting/updating a event record
    #condition obj.organizer means user who created that record
    # request.user means the current logged in user
    #if both cond are True the user can delete/update event record
    def has_object_permission(self, request, view, obj):
        #object level custom permission is for
        #if organizer A has event A (only he should update event A things..no other organizers)
        #if organizer B has event B (only he should update event B things..no other organizers)
        if request.method=='GET':
            return True
        else: # for editing or deleting event
            return obj.organizer==request.user