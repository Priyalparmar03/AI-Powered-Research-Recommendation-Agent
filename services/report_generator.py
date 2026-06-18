import os


class ReportGenerator:

    @staticmethod
    def save_report(
        company_name,
        research,
        challenges,
        recommendations,
        pitch
    ):

        os.makedirs(
            "outputs/reports",
            exist_ok=True
        )

        file_path = (
            f"outputs/reports/"
            f"{company_name.replace(' ','_')}.md"
        )

        with open(
            file_path,
            "w",
            encoding="utf-8"
        ) as f:

            f.write(
                f"# {company_name} Intelligence Report\n\n"
            )

            f.write(research)
            f.write("\n\n---\n\n")

            f.write(challenges)
            f.write("\n\n---\n\n")

            f.write(recommendations)
            f.write("\n\n---\n\n")

            f.write(pitch)

        return file_path