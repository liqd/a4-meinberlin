from django.utils.translation import gettext_lazy as _

from adhocracy4.dashboard import ProjectFormComponent
from adhocracy4.dashboard import components

from . import forms
from . import views


class PlanComponent(ProjectFormComponent):
    identifier = "plans"
    weight = 33
    label = _("Plans")

    form_title = _("Edit Plan")
    form_class = forms.ProjectPlansDashboardForm
    form_template_name = "meinberlin_plans/project_plans_form.html"

    def get_urls(self):
        # Upstream ProjectFormComponent hardcodes ProjectComponentFormView and
        # has no hook for passing the request user to the form. Keep this
        # override in sync with adhocracy4.dashboard.components.forms.
        view = views.ProjectPlansComponentView.as_view(
            component=self,
            title=self.form_title,
            form_class=self.form_class,
            form_template_name=self.form_template_name,
        )
        return [
            (
                r"^projects/(?P<project_slug>[-\w_]+)/{identifier}/$".format(
                    identifier=self.identifier
                ),
                view,
                "dashboard-{identifier}-edit".format(identifier=self.identifier),
            )
        ]


components.register_project(PlanComponent())
