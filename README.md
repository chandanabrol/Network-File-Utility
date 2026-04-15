# Network & File Utility Tool (Python)

A simple Python-based utility tool that performs basic file analysis and network connectivity checks. This project demonstrates fundamental concepts used in IT support and cybersecurity tasks.

---

## 🚀 Features

- File existence and size validation  
- Line and word count analysis  
- Wordlist cleaning (removes spaces and converts to lowercase)  
- Network connectivity check using ping  

---

## 🛠️ Technologies Used

- Python  
- os module (file handling and system operations)  
- subprocess module (network command execution)  

---

## 📂 How It Works

1. User provides a file path  
2. Tool checks whether the file exists and if it is empty  
3. If valid, it counts total lines and words  
4. Optionally cleans file content (removes spaces, converts to lowercase)  
5. User enters an IP address  
6. Tool checks if the host is reachable using ping  

---

## ▶️ How to Run

1. Clone the repository:
git clone https://github.com/chandanabrol/Network-File-Utility

2. Navigate to the folder:
cd Network-File-Utility

3. Run the script:
python network-file-utility.py

4. Follow the prompts:
- Enter file path  
- Choose whether to clean file  
- Enter IP address  

---

## 📌 Example Output

=== Simple Network & File Utility Tool ===

File exist and have data!  
Lines: 1  
Words: 52  

Do you want to clean this file? (yes/no): yes  
Cleaned file saved as cleaned_output.txt  

Enter IP to ping: 8.8.8.8  
Host is reachable  

---

## 🎯 Learning Outcomes

- File handling and validation  
- Text processing and data cleaning  
- Use of system commands in Python  
- Basic networking concepts (ping, connectivity check)  
- Writing modular and reusable functions  

---

## 👨‍💻 Author

Chandan Abrol