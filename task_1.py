filename = "task_1"

try:
       with open(filename,"rt") as fh:
          data = fh.read()

          print("reading file content:")
          print(data)

except FileNotFoundError:
    print(f"Error: the file {filename} was not found ")