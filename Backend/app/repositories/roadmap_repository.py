
from app.repositories.base_repository import BaseRepository
from app.models.roadmap import Roadmap

class RoadmapRepository(BaseRepository):

    def create(
            self,
            *,
            user_id,
            title, 
            description
    ):
        print("roadmap repo hit...")
        roadmap = Roadmap(
            user_id=user_id,
            title=title,
            description=description
        )

        self.db.add(roadmap)
        self.flush()
        print(roadmap.id)

        return roadmap

