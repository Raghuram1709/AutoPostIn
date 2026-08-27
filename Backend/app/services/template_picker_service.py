from app.repositories.template_repository import TemplateRepository
from app.utils.serialize_template import serialize_template
class TemplatePicker:
    def get_template_by_category(self, *, context, category):
        print("template picker is called")
        template_repo = TemplateRepository(context.db)
        templates = template_repo.get_templates(category)
        print("Templates data: ",templates)
        return [
        serialize_template(template)
        for template in templates
        ]

template_picker = TemplatePicker()