def save_note(text):
    with open("note.txt", "w") as f:     # current folder
        f.write(text)

def test_save_note(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)          # "cd" into the empty folder
    save_note("hi")
    assert (tmp_path / "note.txt").read_text() == "hi"
