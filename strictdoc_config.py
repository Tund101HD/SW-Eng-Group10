from strictdoc.core.project_config import ProjectConfig


def create_config() -> ProjectConfig:
    return ProjectConfig(
        project_title="SW-Eng Group 10 – Requirements",
        # Only .sdoc files are requirement documents. StrictDoc would otherwise
        # also parse README.md and the Client-side .md files as documents.
        include_doc_paths=["**.sdoc"],
    )
