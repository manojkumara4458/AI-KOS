from services.relationship_extractor import extract_relationships


class RelationshipAgent:

    def run(self, filename, chunks):

        return extract_relationships(
            filename,
            chunks
        )


relationship_agent = RelationshipAgent()