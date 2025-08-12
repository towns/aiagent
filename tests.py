debug = True


from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.write_file import write_file
from functions.run_python_file import run_python_file

test_cases = [
#    ["calculator", "lorem.txt", get_file_content],
#    ["calculator", "main.py", get_file_content],
#    ["calculator", "pkg/calculator.py", get_file_content],
#    ["calculator", "/bin/cat", get_file_content],
#    ["calculator", "pkg/does_not_exist.py", get_file_content]
#    ["calculator", ".", get_files_info], 
    ["calculator", "pkg", get_files_info],    
    ["calculator", "/bin", get_files_info],
    ["calculator", "../", get_files_info],
    ["calculator", "lorem.txt", "wait, this isn't lorem ipsum", write_file],
    ["calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet", write_file],
    ["calculator", "/tmp/temp.txt", "this should not be allowed", write_file],
    ["calculator", "main.py", run_python_file],
    ["calculator", "main.py", ["3 + 5"], run_python_file],
    ["calculator", "tests.py", run_python_file],
    ["calculator", "../main.py", run_python_file],
    ["calculator", "nonexistent.py", run_python_file]
]


for test_case in test_cases:
    if debug:
        print(f"test case: {test_case}")
        print("--------------------------------")
    
    function_name = test_case[-1]
    function_args = test_case[:-1]

    if debug:
        print(f"function: {function_name}, args: {function_args}")

    print(function_name(*function_args))
    
    
    #print(f"Result for '{test_case[1]} directory")
    #print(test_case[2](test_case[0], test_case[1]))
    
    if debug:
        print("--------------------------------")
    
    
               
