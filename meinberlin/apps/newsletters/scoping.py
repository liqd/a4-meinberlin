from adhocracy4.projects.models import Project


def projects_for_user(user, organisation):
    if organisation is None:
        return Project.objects.none()

    project_qs = Project.objects.filter(organisation=organisation)

    if not user or not user.is_authenticated:
        return Project.objects.none()

    if user.is_superuser or organisation.has_initiator(user):
        return project_qs

    shared_groups = user.groups.all() & organisation.groups.all()
    return project_qs.filter(group__in=shared_groups)
