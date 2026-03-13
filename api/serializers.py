from pydantic import BaseModel, ValidationError

class ProjectSerializer(BaseModel):
    """
    Serializer for Project data.
    """
    id: int
    name: str
    description: str
    start_date: str
    end_date: str

    @classmethod
    def from_model(cls, model):
        """
        Create a serializer instance from a Project model instance.
        """
        try:
            return cls(
                id=model.id,
                name=model.name,
                description=model.description,
                start_date=model.start_date,
                end_date=model.end_date,
            )
        except ValidationError as e:
            raise ValueError(f"Invalid Project model: {e}")

class CodeReviewSerializer(BaseModel):
    """
    Serializer for CodeReview data.
    """
    id: int
    project_id: int
    author: str
    comment: str
    rating: int
    date: str

    @classmethod
    def from_model(cls, model):
        """
        Create a serializer instance from a CodeReview model instance.
        """
        try:
            return cls(
                id=model.id,
                project_id=model.project_id,
                author=model.author,
                comment=model.comment,
                rating=model.rating,
                date=model.date,
            )
        except ValidationError as e:
            raise ValueError(f"Invalid CodeReview model: {e}")

class DefectSerializer(BaseModel):
    """
    Serializer for Defect data.
    """
    id: int
    project_id: int
    description: str
    priority: str
    status: str
    date: str

    @classmethod
    def from_model(cls, model):
        """
        Create a serializer instance from a Defect model instance.
        """
        try:
            return cls(
                id=model.id,
                project_id=model.project_id,
                description=model.description,
                priority=model.priority,
                status=model.status,
                date=model.date,
            )
        except ValidationError as e:
            raise ValueError(f"Invalid Defect model: {e}")