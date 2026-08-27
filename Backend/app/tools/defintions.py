# ROADMAP_SCHEMA = {
#     "type": "function",
#     "function": {
#         "name": "analyze_roadmap",
#         "description": (
#             "Extract the structure from the roadmap document that is attached "
#             "to the current conversation."
#         ),
#         "parameters": {
#             "type": "object",
#             "properties": {}
#         }
#     }
# }

TEMPLATE_SCHEMA = {
    "type": "function",
    "function": {
        "name": "template_picker",
        "description": (
            "Retrieves LinkedIn templates for a content category. "
            "This tool MUST be used before generating LinkedIn content. "
            "Choose the category that best represents the user's primary "
            "content intent."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "category": {
                    "type": "string",
                    "description": (
                        "The template category that best matches the user's "
                        "LinkedIn content request."
                    ),
                    "enum": [
                        "personal branding",
                        "content promotion",
                        "contrarian",
                        "case study",
                        "engagement",
                        "product",
                        "storytelling",
                        "strategy",
                        "educational",
                        "advice",
                    ],
                }
            },
            "required": ["category"],
            "additionalProperties": False,
        },
        "strict": True,
    },
}

SCHEDULE_SCHEMA = {
    "type": "function",
    "function": {
        "name": "schedule_post",
        "description": (
            "Schedule a LinkedIn post by extracting the user's requested "
            "publish time, draft time or draft offset, and timezone. "
            "Do not calculate timestamps; the backend handles date parsing, "
            "validation, and timezone conversion."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "publish_at": {
                    "type": "string",
                    "description": (
                        "The requested publish date and time in natural language, "
                        "e.g. 'tomorrow at 6 PM' or 'next Saturday at 2 PM'."
                    ),
                },
                "draft_at": {
                    "type": ["string", "null"],
                    "description": (
                        "The explicitly requested draft/review date and time. "
                        "Use null if not specified."
                    ),
                },
                "draft_offset_minutes": {
                    "type": ["integer", "null"],
                    "description": (
                        "Minutes before publishing when the draft should be "
                        "available. Use null if not specified."
                    ),
                },
                "timezone": {
                    "type": ["string", "null"],
                    "description": (
                        "The timezone explicitly provided by the user, preferably "
                        "as an IANA timezone such as 'Asia/Kolkata'. Use null if "
                        "not specified."
                    ),
                },
            },
            "required": [
                "publish_at",
                "draft_at",
                "draft_offset_minutes",
                "timezone",
            ],
            "additionalProperties": False,
        },
    },
}