def serialize_template(template: Template) -> dict:
    return {
        "id": str(template.id),
        "name": template.name,
        "description": template.description,
        "category": template.category,
        "purpose": template.purpose,
        "tone": template.tone,
        "sections": [
            {
                "order": section.section_order,
                "name": section.section_name,
                "instruction": section.instruction,
            }
            for section in template.sections
        ]
    }