import pathlib; p = pathlib.Path("."); [p.joinpath(f"ex{i:02d}.py").write_text(f"print(\"Exercise {i} OK\")\n", encoding="utf-8") for i in range(1, 11)]; print("CREATED 10")
