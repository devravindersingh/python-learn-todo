contents = ["All carrots are to be sliced longitudinally.",
            "The carrots were reportedly sliced",
            "The slicing process was well present"]
filenames = ["doc.txt", "report.txt", "presentation.txt"]
for file, content in zip(filenames, contents):
    write_file = open(f"../extra_files/{file}", "w")
    write_file.write("Newer Content " + content + "\n")
    write_file.close()