# from app.ai.prompts import STRUCTURED_ANALYSIS_SYSTEM_PROMPT
# from app.ai.llm import llm
# from app.repositories.roadmap_repository import RoadmapRepository
# from app.runtime.attachment import Attachment

# class RoadmapSevice:
#     def analyze(self, *, context):
#         conversation = context.conversation
#         attachment = conversation.latest_attachment()
#         roadmap_repository = RoadmapRepository(context.db)
#         response = llm.structured_llm(
#             system_prompt=STRUCTURED_ANALYSIS_SYSTEM_PROMPT,
#             user_prompt=attachment.extracted_text
#         )
#         print(response)
#         context.analyzed_roadmap = response.output_parsed
#         # data = response.output_parsed
#         print(vars(attachment))
#         print(attachment.id)
#         # roadmap = roadmap_repository.create(
#         #     user_id=context.user_id,
#         #     title=data.title,
#         #     description=data.description
#         # )
#         # print(roadmap)
#         return response.output_parsed


        

# roadmap_service = RoadmapSevice()