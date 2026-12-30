# ATM 银行模拟系统自动化测试

## 项目简介

本项目基于 Python 面向对象的开源 ATM 银行模拟系统进行二次开发，
围绕银行核心业务开展功能测试、自动化测试、缺陷修复及代码覆盖率分析。

通过引入参数化测试、边界值测试及 Mock 模拟技术，
完善原有自动化测试体系，提高测试覆盖率。

## 技术栈

- Python 3.10
- Pytest 自动化测试框架
- Unittest.mock 模拟测试
- Coverage.py 代码覆盖率分析
- Pytest-html 可视化测试报告
- Git / GitHub 版本管理
- VS Code

## 个人贡献

### 1. 自动化测试开发

- 在原有13条测试用例基础上新增8条测试用例。
- 使用 pytest.mark.parametrize 实现数据驱动测试。
- 针对取款金额设计边界值测试。
- 使用 assert 断言验证账户余额及交易记录。

### 2. Mock 模拟测试

- 使用 unittest.mock.patch 模拟用户键盘输入。
- 实现正确密码登录及错误密码登录自动化验证。
- 验证登录成功后的菜单调用及错误提示。

### 3. 缺陷定位与修复

通过手动功能测试发现登录密码明文显示问题，
定位至 CardReader.py 中的用户输入逻辑，
启用安全输入模式隐藏登录密码，并进行回归验证。

### 4. 代码覆盖率优化

使用 Coverage.py 分析未覆盖代码，
针对身份认证、读卡器及主程序入口补充自动化测试。

## 测试成果

| 测试指标 | 优化前 | 优化后 |
| --- | --- | --- |
| 自动化测试用例 | 13 | 21 |
| 登录自动化测试 | 0 | 2 |
| 测试通过率 | 100% | 100% |
| 身份认证模块覆盖率 | 0% | 100% |
| 读卡器模块覆盖率 | 0% | 100% |
| 主程序覆盖率 | 0% | 95% |
| 整体代码覆盖率 | 35% | 75% |

覆盖率对比基于19条测试和21条测试两次实际测量结果。

## 运行方式

安装依赖

    python -m pip install pytest pytest-html coverage

运行ATM系统

    python main.py

运行自动化测试

    python -m pytest -v

生成HTML测试报告

    python -m pytest --html=report.html --self-contained-html

生成代码覆盖率报告

    python -m coverage run --source=. --omit="test_all.py,*/.venv/*" -m pytest
    python -m coverage html

## 项目来源

本项目基于以下开源项目进行二次开发。

原作者：Anas Mohamed

原项目：https://github.com/anasmohamed05221/Atm-System-OOP

开源协议：MIT License

---

## 原项目说明
# 🏧 ATM System (OOP Project in Python)

This project is an **ATM simulation system** built using **Object-Oriented Programming (OOP)** principles and some **Software Engineering & Object-Oriented Design (OOD) concepts**.  
It demonstrates modular design, class interactions, and transaction handling in a banking environment.

---

## 📌 Project Overview
The system allows customers to interact with a simulated ATM.  
Each account is linked to a card and can perform multiple transactions including deposits, withdrawals, transfers, and balance inquiries.

---

## 🛠 Features
- **Account Management**: Balance tracking and transaction history.  
- **Authentication**: PIN-protected card system.  
- **ATM Operations**:
  - Withdraw money  
  - Deposit money  
  - Balance inquiry  
  - Transaction history view  
  - Change PIN  
  - Transfer money between accounts  
- **Customer & Bank**:
  - Bank manages accounts
  - Customers can hold multiple accounts  

---


## 📐 UML Class Diagram
The following diagram shows the structure and relationships between major classes in the system:

![ATM UML Diagram](AtmUml.png)

---

## ⚙️ Technologies Used
- **Python 3.x**
- **Pycharm**
- **OOP Concepts** (Encapsulation, Inheritance, Abstraction, Polymorphism)
- **SE & OOD Principles**
- **Exception Handling** for robust user interaction  
- **Unit Testing**
- **AI for documentation**

---

## 📖 Some of the applied Principles

    - Object-Oriented Programming (OOP) principles form the core of the project design.
    
    - Single Responsibility Principle (SRP)
    
    - Encapsulation
    
    - Abstraction 
    
    - Polymorphism 
    
    - Open/Closed Principle 
    
    - Object-Oriented Design (OOD) → Classes and relationships are structured for clarity, reusability, and flexibility.

    - Software Engineering (SE) practices → The project follows modular design and clean code conventions for maintainability and scalability.

---

## 🚀 How to Run

1. Clone the repository:
   ```bash
   git clone https://github.com/your-username/AtmSystemOOP.git
   cd AtmSystemOOP
   
2. Run the ATM program:
    python main.py

---

## 🧪 Running Tests

We use pytest for testing. 
To run tests write this in terminal:
    pytest

Expected output:
    collected 13 items
    .............   [100%]

---


## 📂 Project Structure
    
    AtmSystemOOP/
    ├── Account.py
    ├── AtmInterface.py
    ├── Authenticator.py
    ├── Bank.py
    ├── Card.py
    ├── CardReader.py
    ├── Customer.py
    ├── Handlers.py
    ├── Keypad.py
    ├── Screen.py
    ├── Transactions.py
    ├── main.py
    │-- AtmUml.png
    ├── test_all.py
    ├── README.md
    └── requirements.txt

---

## ⚙️ Requirements
    Python 3.10+

    pytest (for running tests)
    
    Install dependencies:
        pip install -r requirements.txt

---

## ✨ Example Workflow

    1. Insert card
    2. Enter PIN
    
    3. Choose from ATM menu:
        -Withdraw money
        -Deposit money
        -View balance
        -Transfer funds
        -Change PIN
        -Exit

---

📌 Potential Improvements

  - Add database integration (SQLite / MySQL) for persistent accounts

  - Add authentication system with PIN encryption

  - Expand to include transaction history export (CSV/Excel)

---

## 👨‍💻 Author

Developed by Anas Mohamed
Computer Science student @ AAST (Arab Academy for Science, Technology & Maritime Transport).

- GitHub: [anasmohamed05221](https://github.com/anasmohamed05221)  
- LinkedIn: [Anas Aly](https://www.linkedin.com/in/anas-aly-5a6a86337/)

---

## 📄 License
This project is licensed under the **MIT License** – feel free to use, modify, and share.  

---

⭐ If you like this project, consider giving it a star on GitHub!

