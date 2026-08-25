import io
import zipfile


def extract_zip(file_path):
    output = []

    try:
        with zipfile.ZipFile(file_path, "r") as archive:

            for name in archive.namelist():

                if name.endswith("/"):
                    continue

                data = archive.read(name)

                output.append(f"\n--- FILE: {name} ---")

                extension = Path(name).suffix.lower()

                if extension == ".txt":
                    output.append(
                        data.decode("utf-8", errors="replace")
                    )

                elif extension == ".zip":
                    with io.BytesIO(data) as nested_zip:
                        with zipfile.ZipFile(nested_zip) as nested:
                            for nested_name in nested.namelist():

                                if nested_name.endswith("/"):
                                    continue

                                nested_data = nested.read(nested_name)

                                output.append(
                                    f"\n--- NESTED FILE: {nested_name} ---"
                                )

                                if nested_name.lower().endswith(".txt"):
                                    output.append(
                                        nested_data.decode(
                                            "utf-8",
                                            errors="replace"
                                        )
                                    )

                else:
                    output.append(
                        f"[Binary or unsupported file: {extension}]"
                    )

        return "\n".join(output)

    except zipfile.BadZipFile:
        return "[Corrupted ZIP archive]"

    except Exception as exc:
        return f"[ZIP extraction failed: {exc}]"