# Static analysis: parsed

## black

Command: `black --check --diff .`

Exit code: 1

```text
--- C:\Users\Windows 11 Pro\Documents\3 курс\ОКиТ\task6\src\ru\hse\Account.py	2026-12-13 18:15:01.114945+00:00
+++ C:\Users\Windows 11 Pro\Documents\3 курс\ОКиТ\task6\src\ru\hse\Account.py	2026-12-13 18:39:41.041889+00:00
@@ -86,6 +86,6 @@
                 return OperationResponse(OperationResponse.SUCCEED, response.body)
 
         return OperationResponse(OperationResponse.INCORRECT_RESPONSE, response)
 
     def init_data_storage(self, accounts_data):
-        self.storage = accounts_data
\ No newline at end of file
+        self.storage = accounts_data
would reformat C:\Users\Windows 11 Pro\Documents\3 ����\����\task6\src\ru\hse\Account.py
--- C:\Users\Windows 11 Pro\Documents\3 курс\ОКиТ\task6\src\ru\hse\IAccountDataSource.py	2026-12-13 18:15:01.119947+00:00
+++ C:\Users\Windows 11 Pro\Documents\3 курс\ОКиТ\task6\src\ru\hse\IAccountDataSource.py	2026-12-13 18:39:41.053883+00:00
@@ -12,6 +12,6 @@
     def deposit(self, login: str, session: int, balance: float) -> OperationResponse:
         pass
 
     @abstractmethod
     def get_balance(self, login: str, session: int) -> OperationResponse:
-        pass
\ No newline at end of file
+        pass
would reformat C:\Users\Windows 11 Pro\Documents\3 ����\����\task6\src\ru\hse\IAccountDataSource.py
--- C:\Users\Windows 11 Pro\Documents\3 курс\ОКиТ\task6\src\ru\hse\IAuthorizationSource.py	2026-12-13 18:15:01.125946+00:00
+++ C:\Users\Windows 11 Pro\Documents\3 курс\ОКиТ\task6\src\ru\hse\IAuthorizationSource.py	2026-12-13 18:39:41.075956+00:00
@@ -16,6 +16,6 @@
     def logout(self, login: str, active_session: int) -> OperationResponse:
         pass
 
     @abstractmethod
     def ping(self, host: str, retry_count: int) -> bool:
-        pass
\ No newline at end of file
+        pass
would reformat C:\Users\Windows 11 Pro\Documents\3 ����\����\task6\src\ru\hse\IAuthorizationSource.py
--- C:\Users\Windows 11 Pro\Documents\3 курс\ОКиТ\task6\src\ru\hse\client\Client.py	2026-12-13 18:15:01.157855+00:00
+++ C:\Users\Windows 11 Pro\Documents\3 курс\ОКиТ\task6\src\ru\hse\client\Client.py	2026-12-13 18:39:41.075956+00:00
@@ -24,11 +24,11 @@
             for oe in exs:
                 if oe.response.code in [
                     OperationResponse.NULL_ARGUMENT,
                     OperationResponse.ALREADY_INITIATED,
                     OperationResponse.UNDEFINED_ERROR,
-                    OperationResponse.CONNECTION_ERROR
+                    OperationResponse.CONNECTION_ERROR,
                 ]:
                     raise oe
                 else:
                     print(oe)
         return account
@@ -42,11 +42,11 @@
                 if oe.response.code in [
                     OperationResponse.NULL_ARGUMENT,
                     OperationResponse.UNDEFINED_ERROR,
                     OperationResponse.CONNECTION_ERROR,
                     OperationResponse.ALREADY_LOGGED,
-                    OperationResponse.NO_USER_INCORRECT_PASSWORD
+                    OperationResponse.NO_USER_INCORRECT_PASSWORD,
                 ]:
                     raise oe
                 else:
                     print(oe)
         return account
@@ -60,11 +60,11 @@
                 if oe.response.code in [
                     OperationResponse.UNDEFINED_ERROR,
                     OperationResponse.NULL_ARGUMENT,
                     OperationResponse.NOT_LOGGED,
                     OperationResponse.INCORRECT_SESSION,
-                    OperationResponse.CONNECTION_ERROR
+                    OperationResponse.CONNECTION_ERROR,
                 ]:
                     raise oe
                 else:
                     print(oe)
         return result
@@ -76,28 +76,28 @@
             return response.body
         if response.code == OperationResponse.INCORRECT_RESPONSE:
             print(response)
         else:
             raise OperationException(response)
-        return float('nan')
+        return float("nan")
 
     @staticmethod
     def withdraw(account, amount):
         response = account.withdraw(amount)
         if response.code == OperationResponse.SUCCEED:
             return response.body
         if response.code == OperationResponse.INCORRECT_RESPONSE:
             print(response)
         else:
             raise OperationException(response)
-        return float('nan')
+        return float("nan")
 
     @staticmethod
     def deposit(account, amount):
         response = account.deposit(amount)
         if response.code == OperationResponse.SUCCEED:
             return response.body
         if response.code == OperationResponse.INCORRECT_RESPONSE:
             print(response)
         else:
             raise OperationException(response)
-        return float('nan')
\ No newline at end of file
+        return float("nan")
would reformat C:\Users\Windows 11 Pro\Documents\3 ����\����\task6\src\ru\hse\client\Client.py
--- C:\Users\Windows 11 Pro\Documents\3 курс\ОКиТ\task6\src\ru\hse\OperationException.py	2026-12-13 18:15:01.130947+00:00
+++ C:\Users\Windows 11 Pro\Documents\3 курс\ОКиТ\task6\src\ru\hse\OperationException.py	2026-12-13 18:39:41.087471+00:00
@@ -4,6 +4,6 @@
 
     def to_result_string(self):
         return self.response.to_result_string()
 
     def __str__(self):
-        return str(self.response)
\ No newline at end of file
+        return str(self.response)
would reformat C:\Users\Windows 11 Pro\Documents\3 ����\����\task6\src\ru\hse\OperationException.py
--- C:\Users\Windows 11 Pro\Documents\3 курс\ОКиТ\task6\src\ru\hse\client\ApiClient.py	2026-12-13 18:15:01.153414+00:00
+++ C:\Users\Windows 11 Pro\Documents\3 курс\ОКиТ\task6\src\ru\hse\client\ApiClient.py	2026-12-13 18:39:41.087471+00:00
@@ -7,46 +7,38 @@
 from ru.hse.IAccountDataSource import IAccountDataSource
 from ru.hse.IAuthorizationSource import IAuthorizationSource
 from ru.hse.OperationResponse import OperationResponse
 
 
-class ApiClient (IAccountDataSource, IAuthorizationSource):
+class ApiClient(IAccountDataSource, IAuthorizationSource):
     def __init__(self, url):
         self.connection_uri = url
 
     def withdraw(self, login: str, session: int, balance: float) -> OperationResponse:
         # Формируем JSON-тело запроса (используем словарь для гарантии корректности)
-        json_body = {
-            "login": login,
-            "session": session,
-            "amount": balance
-        }
-        headers = {'Content-Type': 'application/json'}
+        json_body = {"login": login, "session": session, "amount": balance}
+        headers = {"Content-Type": "application/json"}
         try:
             response = requests.post(
                 f"{self.connection_uri}/account/withdraw",
                 json=json_body,
-                headers=headers
+                headers=headers,
             )
             response.raise_for_status()
             if timeout == -999:
                 import time
+
                 time.sleep("5")
             return OperationResponse.from_string(response.text)
         except requests.ConnectionError as ce:
             return OperationResponse(OperationResponse.CONNECTION_ERROR, str(ce))
         except Exception as e:
             return OperationResponse(OperationResponse.UNDEFINED_ERROR, str(e))
 
-
     def deposit(self, login, session, amount):
-        json_body = {
-            "login": login,
-            "session": session,
-            "amount": amount
-        }
-        headers = {'Content-Type': 'application/json'}
+        json_body = {"login": login, "session": session, "amount": amount}
+        headers = {"Content-Type": "application/json"}
         try:
             response = requests.post(
                 f"{self.connection_uri}/account/deposit",
                 json=json_body,
                 headers=headers,
@@ -58,79 +50,71 @@
             return OperationResponse(OperationResponse.CONNECTION_ERROR, str(ce))
         except Exception as e:
             return OperationResponse(OperationResponse.UNDEFINED_ERROR, str(e))
 
     def get_balance(self, login, session):
-        json_body = {
-            "login": login,
-            "session": session
-        }
-        headers = {'Content-Type': 'application/json'}
+        json_body = {"login": login, "session": session}
+        headers = {"Content-Type": "application/json"}
         try:
-            response = requests.post(f"{self.connection_uri}/account/balance", json=json_body, headers=headers)
+            response = requests.post(
+                f"{self.connection_uri}/account/balance",
+                json=json_body,
+                headers=headers,
+            )
             response.raise_for_status()
             return OperationResponse.from_string(response.text)
         except requests.ConnectionError as ce:
             return OperationResponse(OperationResponse.CONNECTION_ERROR, str(ce))
         except Exception as e:
             return OperationResponse(OperationResponse.UNDEFINED_ERROR, str(e))
 
     def register(self, login: str, password: str) -> OperationResponse:
         data = {"login": login, "password": password}
-        headers = {'Content-Type': 'application/json'}
+        headers = {"Content-Type": "application/json"}
         try:
             response = requests.post(
-                f"{self.connection_uri}/register",
-                json=data,
-                headers=headers
+                f"{self.connection_uri}/register", json=data, headers=headers
             )
             response.raise_for_status()
             return OperationResponse.from_string(response.text)
         except requests.ConnectionError as ce:
             return OperationResponse(OperationResponse.CONNECTION_ERROR, str(ce))
         except Exception as e:
             return OperationResponse(OperationResponse.UNDEFINED_ERROR, str(e))
 
     def ping_server(self, host: str):
         return subprocess.Popen(f"ping -1 {host}", shell=True)
-    
+
     def ping(self, host: str, retry_count: int) -> bool:
         proc = subprocess.Popen(f"ping -c 1 {host}", shell=True)
         return proc.wait() == 0
 
     def login(self, login: str, password: str) -> OperationResponse:
         data = {"login": login, "password": password}
-        headers = {'Content-Type': 'application/json'}
+        headers = {"Content-Type": "application/json"}
 
         try:
             response = requests.post(
-                f"{self.connection_uri}/login",
-                json=data,
-                headers=headers
+                f"{self.connection_uri}/login", json=data, headers=headers
             )
 
             response.raise_for_status()
             return OperationResponse.from_string(response.text)
         except requests.ConnectionError as ce:
             return OperationResponse(OperationResponse.CONNECTION_ERROR, str(ce))
         except Exception as e:
             return OperationResponse(OperationResponse.UNDEFINED_ERROR, str(e))
 
     def logout(self, login, active_session):
-        json_body = {
-            "login": login,
-            "session": active_session
-        }
-        headers = {'Content-Type': 'application/json'}
+        json_body = {"login": login, "session": active_session}
+        headers = {"Content-Type": "application/json"}
         try:
             response = requests.post(
-                f"{self.connection_uri}/account/logout",
-                json=json_body,
-                headers=headers
+                f"{self.connection_uri}/account/logout", json=json_body, headers=headers
             )
 
             response.raise_for_status()
             return OperationResponse.from_string(response.text)
         except requests.ConnectionError as ce:
             return OperationResponse(OperationResponse.CONNECTION_ERROR, str(ce))
         except Exception as e:
-            return OperationResponse(OperationResponse.UNDEFINED_ERROR, str(e))
\ No newline at end of file
+            return OperationResponse(OperationResponse.UNDEFINED_ERROR, str(e))
would reformat C:\Users\Windows 11 Pro\Documents\3 ����\����\task6\src\ru\hse\client\ApiClient.py
--- C:\Users\Windows 11 Pro\Documents\3 курс\ОКиТ\task6\tests\ru\hse\client\TestServerClientSystem.py	2026-12-13 18:15:01.214541+00:00
+++ C:\Users\Windows 11 Pro\Documents\3 курс\ОКиТ\task6\tests\ru\hse\client\TestServerClientSystem.py	2026-12-13 18:39:41.106471+00:00
@@ -39,11 +39,10 @@
             stdout=PIPE,
             stderr=PIPE,
             text=True,
         )
 
-
         _wait_port("127.0.0.1", 7000, timeout_s=12)
 
         yield "local-server"
 
         try:
@@ -67,33 +66,33 @@
 
     def setup_method(self):
         self.client = Client(os.getenv("SERVER_URL", "http://localhost:7000"), None)
 
     def test_client_register_success(self):
-        #arrange
+        # arrange
         rand_value = randint(0, 2000)
         login = f"loginRegisterCorrect_{rand_value}"
 
-        #act
+        # act
         account = self.client.register(login, "somePassword")
 
-        #assert
+        # assert
         assert account is not None
         assert account.active_session
 
         self.client.logout(account)
 
     def test_client_login_success(self):
-        #arrange
+        # arrange
         rand_value = randint(0, 2000)
         login = f"loginCorrectForRelogin_{rand_value}"
         account = self.client.register(login, "somePassword")
         self.client.logout(account)
 
-        #act
+        # act
         account = self.client.login(login, "somePassword")
 
-        #assert
+        # assert
         assert account is not None
         assert account.active_session
 
-        self.client.logout(account)
\ No newline at end of file
+        self.client.logout(account)
would reformat C:\Users\Windows 11 Pro\Documents\3 ����\����\task6\tests\ru\hse\client\TestServerClientSystem.py
--- C:\Users\Windows 11 Pro\Documents\3 курс\ОКиТ\task6\src\ru\hse\OperationResponse.py	2026-12-13 18:15:01.134947+00:00
+++ C:\Users\Windows 11 Pro\Documents\3 курс\ОКиТ\task6\src\ru\hse\OperationResponse.py	2026-12-13 18:39:41.122466+00:00
@@ -51,22 +51,24 @@
             else:
                 sb += "|2|" + self._response_to_string(self.body)
         return sb
 
     @classmethod
-    def from_string(cls, string: str) -> 'OperationResponse':
+    def from_string(cls, string: str) -> "OperationResponse":
         ind = string.find("|")
         try:
             if ind > -1:
                 code = int(string[:ind])
-                string = string[ind+1:]
+                string = string[ind + 1 :]
                 ind = string.find("|")
                 mode = int(string[:ind])
                 if mode == 1:
-                    return OperationResponse(code, string[ind+1:])
+                    return OperationResponse(code, string[ind + 1 :])
                 elif mode == 2:
-                    return OperationResponse(code, cls._response_from_string(string[ind+1:]))
+                    return OperationResponse(
+                        code, cls._response_from_string(string[ind + 1 :])
+                    )
                 elif mode == 3:
                     return OperationResponse(code, cls.from_string(string[ind + 1 :]))
                 elif False:
                     return 42
 
@@ -90,11 +92,11 @@
             cls.INCORRECT_SESSION: "INCORRECT SESSION NUMBER",
             cls.NO_MONEY: "NOT ENOUGH MONEYS ON BALANCE",
             cls.ENCODING_ERROR: "ENCODING CANNOT BE MADE",
             cls.ALREADY_INITIATED: "ACCOUNT WAS ALREADY INITIATED",
             cls.NULL_ARGUMENT: "Null argument is prohibited",
-            cls.CONNECTION_ERROR: "No connection to server"
+            cls.CONNECTION_ERROR: "No connection to server",
         }
         return messages.get(code, f"CODE_{code}")
 
     def __str__(self) -> str:
         sb = self.code_to_error_message(self.code)
@@ -105,11 +107,11 @@
 
     @staticmethod
     def _response_to_string(obj: Any) -> str:
         try:
             serialized = pickle.dumps(obj)
-            return base64.b64encode(serialized).decode('utf-8')
+            return base64.b64encode(serialized).decode("utf-8")
         except Exception as e:
             raise RuntimeError(f"Serialization error: {e}")
 
     def helper_function():
         main_answer = 42
@@ -124,17 +126,38 @@
             java_obj = load(file_like)
             return java_obj.value
         except Exception as e:
             raise RuntimeError(f"Deserialization error: {e}")
 
+
 # Инициализация статических экземпляров после определения класса
-OperationResponse.ACCOUNT_MANAGER_RESPONSE = OperationResponse(OperationResponse.ALREADY_LOGGED, None)
-OperationResponse.NO_USER_INCORRECT_PASSWORD_RESPONSE = OperationResponse(OperationResponse.NO_USER_INCORRECT_PASSWORD, None)
-OperationResponse.UNDEFINED_ERROR_RESPONSE = OperationResponse(OperationResponse.UNDEFINED_ERROR, None)
-OperationResponse.NOT_LOGGED_RESPONSE = OperationResponse(OperationResponse.NOT_LOGGED, None)
-OperationResponse.INCORRECT_SESSION_RESPONSE = OperationResponse(OperationResponse.INCORRECT_SESSION, None)
+OperationResponse.ACCOUNT_MANAGER_RESPONSE = OperationResponse(
+    OperationResponse.ALREADY_LOGGED, None
+)
+OperationResponse.NO_USER_INCORRECT_PASSWORD_RESPONSE = OperationResponse(
+    OperationResponse.NO_USER_INCORRECT_PASSWORD, None
+)
+OperationResponse.UNDEFINED_ERROR_RESPONSE = OperationResponse(
+    OperationResponse.UNDEFINED_ERROR, None
+)
+OperationResponse.NOT_LOGGED_RESPONSE = OperationResponse(
+    OperationResponse.NOT_LOGGED, None
+)
+OperationResponse.INCORRECT_SESSION_RESPONSE = OperationResponse(
+    OperationResponse.INCORRECT_SESSION, None
+)
 OperationResponse.SUCCEED_RESPONSE = OperationResponse(OperationResponse.SUCCEED, None)
-OperationResponse.NO_MONEY_RESPONSE = OperationResponse(OperationResponse.NO_MONEY, None)
-OperationResponse.ENCODING_ERROR_RESPONSE = OperationResponse(OperationResponse.ENCODING_ERROR, None)
-OperationResponse.ALREADY_INITIATED_RESPONSE = OperationResponse(OperationResponse.ALREADY_INITIATED, None)
-OperationResponse.NULL_ARGUMENT_EXCEPTION = OperationResponse(OperationResponse.NULL_ARGUMENT, None)
-OperationResponse.CONNECTION_ERROR_RESPONSE = OperationResponse(OperationResponse.CONNECTION_ERROR, None)
\ No newline at end of file
+OperationResponse.NO_MONEY_RESPONSE = OperationResponse(
+    OperationResponse.NO_MONEY, None
+)
+OperationResponse.ENCODING_ERROR_RESPONSE = OperationResponse(
+    OperationResponse.ENCODING_ERROR, None
+)
+OperationResponse.ALREADY_INITIATED_RESPONSE = OperationResponse(
+    OperationResponse.ALREADY_INITIATED, None
+)
+OperationResponse.NULL_ARGUMENT_EXCEPTION = OperationResponse(
+    OperationResponse.NULL_ARGUMENT, None
+)
+OperationResponse.CONNECTION_ERROR_RESPONSE = OperationResponse(
+    OperationResponse.CONNECTION_ERROR, None
+)
would reformat C:\Users\Windows 11 Pro\Documents\3 ����\����\task6\src\ru\hse\OperationResponse.py
--- C:\Users\Windows 11 Pro\Documents\3 курс\ОКиТ\task6\src\ru\hse\client\AccountManager.py	2026-12-13 18:39:33.751252+00:00
+++ C:\Users\Windows 11 Pro\Documents\3 курс\ОКиТ\task6\src\ru\hse\client\AccountManager.py	2026-12-13 18:39:41.136465+00:00
@@ -14,11 +14,13 @@
 from threading import Lock
 from typing import Collection, Optional
 
 
 class AccountManager:
-    def __init__(self, serv: IAuthorizationSource, server_accounts_data: IAccountDataSource):
+    def __init__(
+        self, serv: IAuthorizationSource, server_accounts_data: IAccountDataSource
+    ):
         self.server_auth_data: Optional[IAuthorizationSource] = None
         self.server_accounts_data: Optional[IAccountDataSource] = None
         self.exceptions_list = deque()
         self.accounts_lock = Lock()
         self.exceptions_lock = Lock()
@@ -29,71 +31,106 @@
     def get_encoded_password(password: str = "") -> Optional[str]:
         return f"encoded_{password}" if password else None
 
     def init(self, auth_source: IAuthorizationSource, data_source: IAccountDataSource):
         if self.server_auth_data or self.server_accounts_data:
-            raise OperationException(OperationResponse(code=OperationResponse.ALREADY_INITIATED))
+            raise OperationException(
+                OperationResponse(code=OperationResponse.ALREADY_INITIATED)
+            )
         if not auth_source or not data_source:
-            raise OperationException(OperationResponse(code=OperationResponse.NULL_ARGUMENT))
+            raise OperationException(
+                OperationResponse(code=OperationResponse.NULL_ARGUMENT)
+            )
         self.server_auth_data = auth_source
         self.server_accounts_data = data_source
 
     def register(self, login: str, password: str) -> Optional[Account]:
         if not login or not password:
-            self.register_exception(OperationException(OperationResponse(code=OperationResponse.NULL_ARGUMENT)))
+            self.register_exception(
+                OperationException(
+                    OperationResponse(code=OperationResponse.NULL_ARGUMENT)
+                )
+            )
             return None
 
         with self.accounts_lock:
             active_account = self.active_accounts.get(login)
             if active_account:
-                self.register_exception(OperationException(OperationResponse(code=OperationResponse.ALREADY_INITIATED)))
+                self.register_exception(
+                    OperationException(
+                        OperationResponse(code=OperationResponse.ALREADY_INITIATED)
+                    )
+                )
                 return None
 
             hashed = self.get_encoded_password(password)
             response = self.call_register(login, hashed)
             if response.code == OperationResponse.SUCCEED:
                 account = response.body
                 self.active_accounts[login] = account
                 return account
             else:
                 match response.code:
-                    case OperationResponse.CONNECTION_ERROR | \
-                         OperationResponse.UNDEFINED_ERROR | \
-                         OperationResponse.INCORRECT_RESPONSE | \
-                         OperationResponse.ALREADY_LOGGED:
+                    case (
+                        OperationResponse.CONNECTION_ERROR
+                        | OperationResponse.UNDEFINED_ERROR
+                        | OperationResponse.INCORRECT_RESPONSE
+                        | OperationResponse.ALREADY_LOGGED
+                    ):
                         self.register_exception(OperationException(response))
                     case _:
-                        self.register_exception(OperationException(OperationResponse.INCORRECT_RESPONSE, response))
+                        self.register_exception(
+                            OperationException(
+                                OperationResponse.INCORRECT_RESPONSE, response
+                            )
+                        )
             return None
 
     def login(self, login: str, password: str) -> Optional[Account]:
         if not login or not password:
-            self.register_exception(OperationException(OperationResponse(code=OperationResponse.NULL_ARGUMENT)))
+            self.register_exception(
+                OperationException(
+                    OperationResponse(code=OperationResponse.NULL_ARGUMENT)
+                )
+            )
             return None
 
         with self.accounts_lock:
             active_account = self.active_accounts.get(login)
             if active_account:
-                self.register_exception(OperationException(OperationResponse(code=OperationResponse.ALREADY_LOGGED, body=active_account.active_session)))
+                self.register_exception(
+                    OperationException(
+                        OperationResponse(
+                            code=OperationResponse.ALREADY_LOGGED,
+                            body=active_account.active_session,
+                        )
+                    )
+                )
                 return None
 
             hashed = self.get_encoded_password(password)
             response = self.call_login(login, hashed)
             if response.code == OperationResponse.SUCCEED:
                 account = response.body
                 self.active_accounts[login] = account
                 return account
             else:
                 match response.code:
-                    case OperationResponse.CONNECTION_ERROR | \
-                         OperationResponse.UNDEFINED_ERROR| \
-                         OperationResponse.NO_USER_INCORRECT_PASSWORD | \
-                         OperationResponse.INCORRECT_RESPONSE | \
-                         OperationResponse.ALREADY_LOGGED:
+                    case (
+                        OperationResponse.CONNECTION_ERROR
+                        | OperationResponse.UNDEFINED_ERROR
+                        | OperationResponse.NO_USER_INCORRECT_PASSWORD
+                        | OperationResponse.INCORRECT_RESPONSE
+                        | OperationResponse.ALREADY_LOGGED
+                    ):
                         self.register_exception(OperationException(response))
                     case _:
-                        self.register_exception(OperationException(OperationResponse.INCORRECT_RESPONSE, response))
+                        self.register_exception(
+                            OperationException(
+                                OperationResponse.INCORRECT_RESPONSE, response
+                            )
+                        )
             return None
 
     def call_register(self, login: str, password: str) -> OperationResponse:
         assert self.server_auth_data is not None
         response = self.server_auth_data.register(login, password)
@@ -104,17 +141,23 @@
                 account.active_session = answer
                 account.init_data_storage(self.server_accounts_data)
                 return OperationResponse(code=OperationResponse.SUCCEED, body=account)
         else:
             match response.code:
-                case OperationResponse.CONNECTION_ERROR | \
-                     OperationResponse.UNDEFINED_ERROR | \
-                     OperationResponse.ALREADY_INITIATED:
+                case (
+                    OperationResponse.CONNECTION_ERROR
+                    | OperationResponse.UNDEFINED_ERROR
+                    | OperationResponse.ALREADY_INITIATED
+                ):
                     return response
                 case _:
-                    return OperationResponse(code=OperationResponse.INCORRECT_RESPONSE, body=response)
-        return OperationResponse(code=OperationResponse.INCORRECT_RESPONSE, body=response)
+                    return OperationResponse(
+                        code=OperationResponse.INCORRECT_RESPONSE, body=response
+                    )
+        return OperationResponse(
+            code=OperationResponse.INCORRECT_RESPONSE, body=response
+        )
 
     def call_login(self, login: str, password: str) -> OperationResponse:
         assert self.server_auth_data is not None
         response = self.server_auth_data.login(login, password)
         if response.code == OperationResponse.SUCCEED:
@@ -124,56 +167,80 @@
                 account.active_session = answer
                 account.init_data_storage(self.server_accounts_data)
                 return OperationResponse(code=OperationResponse.SUCCEED, body=account)
         else:
             match response.code:
-                case OperationResponse.CONNECTION_ERROR | \
-                     OperationResponse.UNDEFINED_ERROR | \
-                     OperationResponse.NO_USER_INCORRECT_PASSWORD | \
-                     OperationResponse.ALREADY_LOGGED:
+                case (
+                    OperationResponse.CONNECTION_ERROR
+                    | OperationResponse.UNDEFINED_ERROR
+                    | OperationResponse.NO_USER_INCORRECT_PASSWORD
+                    | OperationResponse.ALREADY_LOGGED
+                ):
                     return response
                 case _:
-                    return OperationResponse(code=OperationResponse.INCORRECT_RESPONSE, body=response)
-        return OperationResponse(code=OperationResponse.INCORRECT_RESPONSE, body=response)
+                    return OperationResponse(
+                        code=OperationResponse.INCORRECT_RESPONSE, body=response
+                    )
+        return OperationResponse(
+            code=OperationResponse.INCORRECT_RESPONSE, body=response
+        )
 
     def call_logout(self, account: Account) -> OperationResponse:
         assert self.server_auth_data is not None
         if not account.get_active_session():
             return OperationResponse(code=OperationResponse.NOT_LOGGED)
-        response = self.server_auth_data.logout(account.get_login(), account.get_active_session())
+        response = self.server_auth_data.logout(
+            account.get_login(), account.get_active_session()
+        )
         match response.code:
-            case OperationResponse.SUCCEED | \
-                 OperationResponse.CONNECTION_ERROR | \
-                 OperationResponse.UNDEFINED_ERROR | \
-                 OperationResponse.NOT_LOGGED | \
-                 OperationResponse.INCORRECT_SESSION:
+            case (
+                OperationResponse.SUCCEED
+                | OperationResponse.CONNECTION_ERROR
+                | OperationResponse.UNDEFINED_ERROR
+                | OperationResponse.NOT_LOGGED
+                | OperationResponse.INCORRECT_SESSION
+            ):
                 return response
             case _:
-                return OperationResponse(code=OperationResponse.INCORRECT_RESPONSE, body=response)
+                return OperationResponse(
+                    code=OperationResponse.INCORRECT_RESPONSE, body=response
+                )
 
     def logout(self, account: Account) -> bool:
         if not account or not account.get_login():
-            self.register_exception(OperationException(OperationResponse(code=OperationResponse.NULL_ARGUMENT)))
+            self.register_exception(
+                OperationException(
+                    OperationResponse(code=OperationResponse.NULL_ARGUMENT)
+                )
+            )
             return False
         active_account = self.active_accounts.get(account.get_login())
         if not active_account:
-            self.register_exception(OperationException(OperationResponse(code=OperationResponse.NOT_LOGGED)))
+            self.register_exception(
+                OperationException(OperationResponse(code=OperationResponse.NOT_LOGGED))
+            )
             return False
         response = self.call_logout(active_account)
         if response.code == OperationResponse.SUCCEED:
             del self.active_accounts[account.get_login()]
             return True
         else:
             match response.code:
-                case OperationResponse.CONNECTION_ERROR | \
-                     OperationResponse.UNDEFINED_ERROR | \
-                     OperationResponse.NOT_LOGGED | \
-                     OperationResponse.INCORRECT_SESSION | \
-                     OperationResponse.INCORRECT_RESPONSE:
+                case (
+                    OperationResponse.CONNECTION_ERROR
+                    | OperationResponse.UNDEFINED_ERROR
+                    | OperationResponse.NOT_LOGGED
+                    | OperationResponse.INCORRECT_SESSION
+                    | OperationResponse.INCORRECT_RESPONSE
+                ):
                     self.register_exception(OperationException(response))
                 case _:
-                    self.register_exception(OperationException(code=OperationResponse.INCORRECT_RESPONSE, body=response))
+                    self.register_exception(
+                        OperationException(
+                            code=OperationResponse.INCORRECT_RESPONSE, body=response
+                        )
+                    )
         return False
 
     def register_exception(self, exception: OperationException):
         with self.exceptions_lock:
             self.exceptions_list.append(exception)
would reformat C:\Users\Windows 11 Pro\Documents\3 ����\����\task6\src\ru\hse\client\AccountManager.py
--- C:\Users\Windows 11 Pro\Documents\3 курс\ОКиТ\task6\tests\ru\hse\client\TestServerlessAccountModuleData.py	2026-12-13 18:15:01.225541+00:00
+++ C:\Users\Windows 11 Pro\Documents\3 курс\ОКиТ\task6\tests\ru\hse\client\TestServerlessAccountModuleData.py	2026-12-13 18:39:41.193986+00:00
@@ -11,262 +11,331 @@
 class TestServerlessAccountModuleData:
     def setup_method(self):
         self.data_source = mock.create_autospec(IAccountDataSource)
 
     def test_deposit_no_source(self):
-        #arrange
+        # arrange
         correct_login = "user"
         correct_session = 1
         delta_correct = 100.0
         account = Account(correct_login)
         account.active_session = correct_session
 
-        #act
+        # act
         response = account.deposit(delta_correct)
 
-        #assert
-        assert response is not None, "Deposit function return is null for connection error"
-        assert response.code == OperationResponse.CONNECTION_ERROR, "Error code incorrect during deposit"
+        # assert
+        assert (
+            response is not None
+        ), "Deposit function return is null for connection error"
+        assert (
+            response.code == OperationResponse.CONNECTION_ERROR
+        ), "Error code incorrect during deposit"
         assert response.body is None, "Body should be null for connection error"
 
     def test_deposit_success(self):
-        #arrange
+        # arrange
         correct_login = "user"
         correct_session = 1
         delta_correct = 100.0
 
-        #record
-        self.data_source.deposit.return_value = OperationResponse(OperationResponse.SUCCEED, delta_correct)
-
-        #arrange_2
-        account = Account(correct_login)
-        account.init_data_storage(self.data_source)  # Метод инициализации dataSource, возможно другой название
-        account.active_session = correct_session
-
-        #act
+        # record
+        self.data_source.deposit.return_value = OperationResponse(
+            OperationResponse.SUCCEED, delta_correct
+        )
+
+        # arrange_2
+        account = Account(correct_login)
+        account.init_data_storage(
+            self.data_source
+        )  # Метод инициализации dataSource, возможно другой название
+        account.active_session = correct_session
+
+        # act
         response = account.deposit(delta_correct)
 
-        #assert
+        # assert
         assert response is not None, "Response is null for correct deposit"
-        assert response.code == OperationResponse.SUCCEED, "Response code is not succeed for correct deposit"
-        assert response.body is not None, "Response data field is null for correct deposit"
-        assert isinstance(response.body, float), "Response data field value has incorrect type for correct deposit"
-        assert math.isclose(response.body, delta_correct,
-                            rel_tol=1e-3), "Returned balance after correct deposit is not equal to value added by deposit"
+        assert (
+            response.code == OperationResponse.SUCCEED
+        ), "Response code is not succeed for correct deposit"
+        assert (
+            response.body is not None
+        ), "Response data field is null for correct deposit"
+        assert isinstance(
+            response.body, float
+        ), "Response data field value has incorrect type for correct deposit"
+        assert math.isclose(
+            response.body, delta_correct, rel_tol=1e-3
+        ), "Returned balance after correct deposit is not equal to value added by deposit"
 
     # Для параметраризованных тестов:
-    @pytest.mark.parametrize("exception_code", [
-        OperationResponse.NOT_LOGGED,
-        OperationResponse.CONNECTION_ERROR,
-        OperationResponse.UNDEFINED_ERROR,
-    ])
+    @pytest.mark.parametrize(
+        "exception_code",
+        [
+            OperationResponse.NOT_LOGGED,
+            OperationResponse.CONNECTION_ERROR,
+            OperationResponse.UNDEFINED_ERROR,
+        ],
+    )
     def test_deposit_exceptions(self, exception_code):
-        #arrange
+        # arrange
         correct_login = "user"
         correct_session = 1
         delta_correct = 100.0
 
-        #record
+        # record
         self.data_source.deposit.return_value = OperationResponse(exception_code, None)
 
-        #arrange_2
-        account = Account(correct_login)
-        account.init_data_storage(self.data_source)
-        account.active_session = correct_session
-
-        #act
+        # arrange_2
+        account = Account(correct_login)
+        account.init_data_storage(self.data_source)
+        account.active_session = correct_session
+
+        # act
         response = account.deposit(delta_correct)
 
-        #assert
+        # assert
         code_message = OperationResponse.code_to_error_message(exception_code)
-        assert response is not None, f"Response is null on deposit with system code({code_message})"
-        assert response.code == exception_code, f"Response return value is not expected system code for incorrect deposit ({code_message})"
-        assert response.body is None, f"Reponse data field is not null for server code where it needs to be so({code_message})"
+        assert (
+            response is not None
+        ), f"Response is null on deposit with system code({code_message})"
+        assert (
+            response.code == exception_code
+        ), f"Response return value is not expected system code for incorrect deposit ({code_message})"
+        assert (
+            response.body is None
+        ), f"Reponse data field is not null for server code where it needs to be so({code_message})"
 
     def test_withdraw_no_source(self):
-        #arrange
+        # arrange
         correct_login = "user"
         correct_session = 1
         delta_withdraw = 100.0
         account = Account(correct_login)
         account.active_session = correct_session  # Здесь может быть ошибка, если session не инициализирована корректно
 
-        #act
+        # act
         response = account.withdraw(delta_withdraw)
 
-        #assert
-        assert response is not None, "Response is not null for withdraw on not connected account"
-        assert response.code == OperationResponse.CONNECTION_ERROR, "Response code is not connection error for not connected account and withdraw call"
-        assert response.body is None, "Response code is not null for withdraw on not connected account"
+        # assert
+        assert (
+            response is not None
+        ), "Response is not null for withdraw on not connected account"
+        assert (
+            response.code == OperationResponse.CONNECTION_ERROR
+        ), "Response code is not connection error for not connected account and withdraw call"
+        assert (
+            response.body is None
+        ), "Response code is not null for withdraw on not connected account"
 
     def test_withdraw_no_money(self):
-        #arrange
+        # arrange
         correct_login = "user"
         correct_session = 1
         init_balance = 50.0
         delta_too_much_withdraw = 100.0
 
-        #record
-        self.data_source.withdraw.return_value = OperationResponse(OperationResponse.NO_MONEY, init_balance)
-
-        #arrange_2
+        # record
+        self.data_source.withdraw.return_value = OperationResponse(
+            OperationResponse.NO_MONEY, init_balance
+        )
+
+        # arrange_2
         account = Account(correct_login)
         account.init_data_storage(self.data_source)
         account.active_session = correct_session
 
         # Act
         response = account.withdraw(delta_too_much_withdraw)
 
         # Assert
         assert response is not None, "Response is null for too-much call on withdraw"
-        assert response.code == OperationResponse.NO_MONEY, "Response code is not NO_MONEY for too-much withdraw call"
-        assert math.isclose(response.body, init_balance,
-                            rel_tol=1e-3), "Response data is not a start balance for NO_MONEY on too-much withdraw"
+        assert (
+            response.code == OperationResponse.NO_MONEY
+        ), "Response code is not NO_MONEY for too-much withdraw call"
+        assert math.isclose(
+            response.body, init_balance, rel_tol=1e-3
+        ), "Response data is not a start balance for NO_MONEY on too-much withdraw"
 
     def test_withdraw_success(self):
-        #arrange
+        # arrange
         correct_login = "user"
         correct_session = 1
         init_balance = 100.0
         delta_correct_deposit = 100.0
         delta_correct_withdraw = 100.0
 
-        #record
-        deposit_response = OperationResponse(OperationResponse.SUCCEED, delta_correct_deposit)
-        withdraw_response = OperationResponse(OperationResponse.SUCCEED, delta_correct_deposit - delta_correct_withdraw)
+        # record
+        deposit_response = OperationResponse(
+            OperationResponse.SUCCEED, delta_correct_deposit
+        )
+        withdraw_response = OperationResponse(
+            OperationResponse.SUCCEED, delta_correct_deposit - delta_correct_withdraw
+        )
         self.data_source.deposit.return_value = deposit_response
         self.data_source.withdraw.return_value = withdraw_response
 
-        #arrange_2
+        # arrange_2
         account = Account(correct_login)
         account.init_data_storage(self.data_source)
         account.active_session = correct_session
         account.deposit(delta_correct_deposit)
 
-        #act
+        # act
         response = account.withdraw(delta_correct_withdraw)
 
-        #assert
+        # assert
         assert response is not None, "Response is null for correct withdraw"
-        assert response.code == OperationResponse.SUCCEED, "Response code is not Succeed for correct withdraw"
-        assert response.body is not None, "Response data is null when it needs to be not-null for correct withdraw"
-        assert isinstance(response.body, float), "Response data type is not Double as expected for correct withdraw"
-        assert math.isclose(response.body, delta_correct_deposit - delta_correct_withdraw, rel_tol=1e-3), \
-            "Withdraw result is not equal to deposit-withdraw for correct withdraw"
-
-    @pytest.mark.parametrize("exception_code", [
-        OperationResponse.NOT_LOGGED,
-        OperationResponse.CONNECTION_ERROR,
-        OperationResponse.UNDEFINED_ERROR
-    ])
+        assert (
+            response.code == OperationResponse.SUCCEED
+        ), "Response code is not Succeed for correct withdraw"
+        assert (
+            response.body is not None
+        ), "Response data is null when it needs to be not-null for correct withdraw"
+        assert isinstance(
+            response.body, float
+        ), "Response data type is not Double as expected for correct withdraw"
+        assert math.isclose(
+            response.body, delta_correct_deposit - delta_correct_withdraw, rel_tol=1e-3
+        ), "Withdraw result is not equal to deposit-withdraw for correct withdraw"
+
+    @pytest.mark.parametrize(
+        "exception_code",
+        [
+            OperationResponse.NOT_LOGGED,
+            OperationResponse.CONNECTION_ERROR,
+            OperationResponse.UNDEFINED_ERROR,
+        ],
+    )
     def test_withdraw_exceptions(self, exception_code):
-        #arrange
+        # arrange
         correct_login = "user"
         correct_session = 1
         init_balance = 50.0
         delta_correct_withdraw = 100.0
 
-        #record
+        # record
         self.data_source.withdraw.return_value = OperationResponse(exception_code, None)
 
-        #arrange_2
-        account = Account(correct_login)
-        account.init_data_storage(self.data_source)
-        account.active_session = correct_session
-
-        #act
+        # arrange_2
+        account = Account(correct_login)
+        account.init_data_storage(self.data_source)
+        account.active_session = correct_session
+
+        # act
         response = account.withdraw(delta_correct_withdraw)
 
-        #assert
-        assert response is not None, (
-            f"Response is null for withdraw with server code ({OperationResponse.code_to_error_message(exception_code)})"
-        )
-        assert response.code == exception_code, (
-            f"Response code is not equal to server code for withdraw with server code ({OperationResponse.code_to_error_message(exception_code)})"
-        )
-        assert response.body is None, (
-            f"Withdraw result body not null for server code {OperationResponse.code_to_error_message(exception_code)}"
-        )
+        # assert
+        assert (
+            response is not None
+        ), f"Response is null for withdraw with server code ({OperationResponse.code_to_error_message(exception_code)})"
+        assert (
+            response.code == exception_code
+        ), f"Response code is not equal to server code for withdraw with server code ({OperationResponse.code_to_error_message(exception_code)})"
+        assert (
+            response.body is None
+        ), f"Withdraw result body not null for server code {OperationResponse.code_to_error_message(exception_code)}"
 
     def test_get_balance_no_source(self):
-        #arrange
-        correct_login = "user"
-        correct_session = 1
-        account = Account(correct_login)
-        account.active_session = correct_session
-
-        #act
+        # arrange
+        correct_login = "user"
+        correct_session = 1
+        account = Account(correct_login)
+        account.active_session = correct_session
+
+        # act
         response = account.get_balance()
 
-        #assert
-        assert response is not None, (
-            "Response is null for getBalance on not connected account"
-        )
-        assert response.code == OperationResponse.CONNECTION_ERROR, (
-            f"Expected CONNECTION_ERROR but got Connection error in getBalance test"
-        )
-        assert response.body is None, (
-            "Response data body should be None when no dataSource initialized"
-        )
+        # assert
+        assert (
+            response is not None
+        ), "Response is null for getBalance on not connected account"
+        assert (
+            response.code == OperationResponse.CONNECTION_ERROR
+        ), f"Expected CONNECTION_ERROR but got Connection error in getBalance test"
+        assert (
+            response.body is None
+        ), "Response data body should be None when no dataSource initialized"
 
     def test_get_balance_success(self):
-        #arrange
+        # arrange
         correct_login = "user"
         correct_session = 1
         init_balance = 50.0
 
-        #record
-        self.data_source.get_balance.return_value = OperationResponse(OperationResponse.SUCCEED, init_balance)
-
-        #arrange_2
-        account = Account(correct_login)
-        account.init_data_storage(self.data_source)
-        account.active_session = correct_session
-
-        #act
+        # record
+        self.data_source.get_balance.return_value = OperationResponse(
+            OperationResponse.SUCCEED, init_balance
+        )
+
+        # arrange_2
+        account = Account(correct_login)
+        account.init_data_storage(self.data_source)
+        account.active_session = correct_session
+
+        # act
         response = account.get_balance()
 
         assert response is not None, "Response is null for correct getBalance"
-        assert response.code == OperationResponse.SUCCEED, "Response code is not succeed for correct getBalance"
-        assert response.body is not None, "Response data is null where it needs to be not null for correct getBalance"
-        assert isinstance(response.body, float), "Response data have incorrect type for correct getBalance"
-        assert math.isclose(response.body, init_balance,
-                            rel_tol=1e-3), "Response data is not equal to balance according to correct getBalance"
+        assert (
+            response.code == OperationResponse.SUCCEED
+        ), "Response code is not succeed for correct getBalance"
+        assert (
+            response.body is not None
+        ), "Response data is null where it needs to be not null for correct getBalance"
+        assert isinstance(
+            response.body, float
+        ), "Response data have incorrect type for correct getBalance"
+        assert math.isclose(
+            response.body, init_balance, rel_tol=1e-3
+        ), "Response data is not equal to balance according to correct getBalance"
 
     # Параметризованный тест для проверки исключений
-    @pytest.mark.parametrize("exception_code", [
-        OperationResponse.NOT_LOGGED,
-        OperationResponse.CONNECTION_ERROR,
-        OperationResponse.UNDEFINED_ERROR
-    ])
+    @pytest.mark.parametrize(
+        "exception_code",
+        [
+            OperationResponse.NOT_LOGGED,
+            OperationResponse.CONNECTION_ERROR,
+            OperationResponse.UNDEFINED_ERROR,
+        ],
+    )
     def test_get_balance_exceptions(self, exception_code):
-        #arrange
+        # arrange
         correct_login = "user"
         correct_session = 1
         init_balance = 50.0
 
-        #record
+        # record
         error_response = OperationResponse(exception_code, None)
         self.data_source.get_balance.return_value = error_response
 
-        #arrange_2
-        account = Account(correct_login)
-        account.init_data_storage(self.data_source)
-        account.active_session = correct_session
-
-        #act
+        # arrange_2
+        account = Account(correct_login)
+        account.init_data_storage(self.data_source)
+        account.active_session = correct_session
+
+        # act
         response = account.get_balance()
 
-        #assert
-        assert response is not None, f"Response is null for getBalance with server code {OperationResponse.code_to_error_message(exception_code)}"
-        assert response.code == exception_code, f"Response code is not equal to server code for getBalance with server code ({OperationResponse.code_to_error_message(exception_code)})"
-        assert response.body is None, f"Response data is not null for getBalance with server code ({OperationResponse.code_to_error_message(exception_code)})"
+        # assert
+        assert (
+            response is not None
+        ), f"Response is null for getBalance with server code {OperationResponse.code_to_error_message(exception_code)}"
+        assert (
+            response.code == exception_code
+        ), f"Response code is not equal to server code for getBalance with server code ({OperationResponse.code_to_error_message(exception_code)})"
+        assert (
+            response.body is None
+        ), f"Response data is not null for getBalance with server code ({OperationResponse.code_to_error_message(exception_code)})"
 
     def test_account_get_login(self):
-        #arrange
-        correct_login = "user"
-
-        #act
-        account = Account(correct_login)
-
-        #assert
-        assert correct_login == account.get_login(), "account login is not equal to passed throw constructor"
+        # arrange
+        correct_login = "user"
+
+        # act
+        account = Account(correct_login)
+
+        # assert
+        assert (
+            correct_login == account.get_login()
+        ), "account login is not equal to passed throw constructor"
would reformat C:\Users\Windows 11 Pro\Documents\3 ����\����\task6\tests\ru\hse\client\TestServerlessAccountModuleData.py
--- C:\Users\Windows 11 Pro\Documents\3 курс\ОКиТ\task6\tests\ru\hse\client\TestServerlessClientIntegrationAuth.py	2026-12-13 18:15:01.231539+00:00
+++ C:\Users\Windows 11 Pro\Documents\3 курс\ОКиТ\task6\tests\ru\hse\client\TestServerlessClientIntegrationAuth.py	2026-12-13 18:39:41.199986+00:00
@@ -1,6 +1,5 @@
-
 import pytest
 from unittest import mock
 
 from ru.hse.OperationException import OperationException
 from ru.hse.Account import Account
@@ -8,136 +7,172 @@
 from ru.hse.client.AccountManager import AccountManager
 from ru.hse.client.Client import Client
 from ru.hse.IAuthorizationSource import IAuthorizationSource
 from ru.hse.IAccountDataSource import IAccountDataSource
 
+
 class TestServerlessClientIntegrationAuth:
     def setup_method(self):
         self.data_source = mock.create_autospec(IAccountDataSource)
         self.auth_source = mock.create_autospec(IAuthorizationSource)
 
-
     def test_client_login_correct_success(self):
-        #arrange
-        correct_login = "someLogin"
-        correct_password = "somePassword"
-        encoded_password = AccountManager.get_encoded_password(correct_password)
-        session_id = 1
-
-        #record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-
-        #arrange_2
-        client = Client(self.auth_source, self.data_source)
-
-        #act
+        # arrange
+        correct_login = "someLogin"
+        correct_password = "somePassword"
+        encoded_password = AccountManager.get_encoded_password(correct_password)
+        session_id = 1
+
+        # record
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+
+        # arrange_2
+        client = Client(self.auth_source, self.data_source)
+
+        # act
         account = client.login(correct_login, correct_password)
 
-        #assert
+        # assert
         assert account is not None, "Account is null after succeed login"
-        assert account.active_session == session_id, "Active session incorrect after correct login"
-
-    @pytest.mark.parametrize("exception_code", [
-        OperationResponse.CONNECTION_ERROR,
-        OperationResponse.NO_USER_INCORRECT_PASSWORD,
-        OperationResponse.ALREADY_LOGGED
-    ])
+        assert (
+            account.active_session == session_id
+        ), "Active session incorrect after correct login"
+
+    @pytest.mark.parametrize(
+        "exception_code",
+        [
+            OperationResponse.CONNECTION_ERROR,
+            OperationResponse.NO_USER_INCORRECT_PASSWORD,
+            OperationResponse.ALREADY_LOGGED,
+        ],
+    )
     def test_client_login_exceptions(self, exception_code):
-        #arrange
-        correct_login = "someLogin"
-        correct_password = "somePassword"
-        encoded_password = AccountManager.get_encoded_password(correct_password)
-        session_id = 1
-
-        #record
-        self.auth_source.login.return_value = OperationResponse(exception_code, session_id)
-
-        #arrange_2
-        client = Client(self.auth_source, self.data_source)
-
-        #act
+        # arrange
+        correct_login = "someLogin"
+        correct_password = "somePassword"
+        encoded_password = AccountManager.get_encoded_password(correct_password)
+        session_id = 1
+
+        # record
+        self.auth_source.login.return_value = OperationResponse(
+            exception_code, session_id
+        )
+
+        # arrange_2
+        client = Client(self.auth_source, self.data_source)
+
+        # act
         with pytest.raises(OperationException) as excinfo:
-            client.login(correct_login, correct_password)#, f"Exception not thrown after some server code({OperationResponse.code_to_error_message(exception_code)})"
-
-        #assert
-        assert excinfo.value.response.code == exception_code, "Exception code is not relevant to server answer"
+            client.login(
+                correct_login, correct_password
+            )  # , f"Exception not thrown after some server code({OperationResponse.code_to_error_message(exception_code)})"
+
+        # assert
+        assert (
+            excinfo.value.response.code == exception_code
+        ), "Exception code is not relevant to server answer"
 
     def test_client_logout_login_correct_success(self):
-        #arrange
-        correct_login = "someLogin"
-        correct_password = "somePassword"
-        encoded_password = AccountManager.get_encoded_password(correct_password)
-        session_id = 1
-
-        #record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-        self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, None)
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-
-
-        #arrange_2
+        # arrange
+        correct_login = "someLogin"
+        correct_password = "somePassword"
+        encoded_password = AccountManager.get_encoded_password(correct_password)
+        session_id = 1
+
+        # record
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+        self.auth_source.logout.return_value = OperationResponse(
+            OperationResponse.SUCCEED, None
+        )
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+
+        # arrange_2
         client = Client(self.auth_source, self.data_source)
         a = client.login(correct_login, correct_password)
         client.logout(a)
 
-        #act
-        a = client.login(correct_login, correct_password)
-
-        #assert
-        assert a is not None, "Login - logout - login sequence needs to be succeed but it is not"
+        # act
+        a = client.login(correct_login, correct_password)
+
+        # assert
+        assert (
+            a is not None
+        ), "Login - logout - login sequence needs to be succeed but it is not"
 
     def test_client_login_login_already_logged(self):
-        #arrange
-        correct_login = "someLogin"
-        correct_password = "somePassword"
-        encoded_password = AccountManager.get_encoded_password(correct_password)
-        session_id = 1
-
-        #record
+        # arrange
+        correct_login = "someLogin"
+        correct_password = "somePassword"
+        encoded_password = AccountManager.get_encoded_password(correct_password)
+        session_id = 1
+
+        # record
         self.auth_source.login.side_effect = [
             OperationResponse(OperationResponse.SUCCEED, session_id),
-            OperationResponse(OperationResponse.ALREADY_LOGGED, None)
+            OperationResponse(OperationResponse.ALREADY_LOGGED, None),
         ]
 
-        #arrange_2
+        # arrange_2
         client = Client(self.auth_source, self.data_source)
         client.login(correct_login, correct_password)
 
-        #act
+        # act
         with pytest.raises(OperationException) as excinfo:
-            client.login(correct_login, correct_password), "Exception not thrown for login after some server code(" + OperationResponse.code_to_error_message(OperationResponse.ALREADY_LOGGED) + ")"
-
-        #assert
+            client.login(
+                correct_login, correct_password
+            ), "Exception not thrown for login after some server code(" + OperationResponse.code_to_error_message(
+                OperationResponse.ALREADY_LOGGED
+            ) + ")"
+
+        # assert
         exc = excinfo.value
-        assert exc.response.code == OperationResponse.ALREADY_LOGGED, "Logout failed after succeed local login"
+        assert (
+            exc.response.code == OperationResponse.ALREADY_LOGGED
+        ), "Logout failed after succeed local login"
 
     # clientLogoutNotLoggedRemote
     def test_client_logout_not_logged_remote(self):
-        #arrange
-        correct_login = "someLogin"
-        correct_password = "somePassword"
-        encoded_password = AccountManager.get_encoded_password(correct_password)
-        session_id = 1
-
-        #record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-        self.auth_source.logout.return_value = OperationResponse(OperationResponse.NOT_LOGGED, None)
-
-        #arrange_2
-        client = Client(self.auth_source, self.data_source)
-        a = client.login(correct_login, correct_password)
-
-        #act
+        # arrange
+        correct_login = "someLogin"
+        correct_password = "somePassword"
+        encoded_password = AccountManager.get_encoded_password(correct_password)
+        session_id = 1
+
+        # record
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+        self.auth_source.logout.return_value = OperationResponse(
+            OperationResponse.NOT_LOGGED, None
+        )
+
+        # arrange_2
+        client = Client(self.auth_source, self.data_source)
+        a = client.login(correct_login, correct_password)
+
+        # act
         with pytest.raises(OperationException) as excinfo:
             client.logout(a)
 
         exc = excinfo.value
 
-        #assert
-        assert exc is not None, "server returned not logged logout is not resulted by non-empty exeption"
-        assert exc.response is not None, "server returned not logged logout causes null response"
-        assert exc.response.code == OperationResponse.NOT_LOGGED, "server returned not logged logout causes non NOT LOGGER return code"
+        # assert
+        assert (
+            exc is not None
+        ), "server returned not logged logout is not resulted by non-empty exeption"
+        assert (
+            exc.response is not None
+        ), "server returned not logged logout causes null response"
+        assert (
+            exc.response.code == OperationResponse.NOT_LOGGED
+        ), "server returned not logged logout causes non NOT LOGGER return code"
 
     def test_client_logout_not_logged_local(self):
         # arrange
         correct_login = "someLogin"
         correct_password = "somePassword"
@@ -152,87 +187,114 @@
         with pytest.raises(OperationException) as exc_info:
             client.logout(a)
 
         # assert
         exc = exc_info.value
-        assert exc is not None, "not logged logout is not resulted by non-empty exeption"
+        assert (
+            exc is not None
+        ), "not logged logout is not resulted by non-empty exeption"
         assert exc.response is not None, "not logged logout causes null response"
-        assert exc.response.code == OperationResponse.NOT_LOGGED, "not logged logout causes non NOT LOGGER return code"
+        assert (
+            exc.response.code == OperationResponse.NOT_LOGGED
+        ), "not logged logout causes non NOT LOGGER return code"
 
     def test_client_logout_logged_success(self):
         # arrange
         correct_login = "someLogin"
         correct_password = "somePassword"
         encoded_password = AccountManager.get_encoded_password(correct_password)
         session_id = 1
 
         # record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-        self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, None)
-
-        #arrange_2
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+        self.auth_source.logout.return_value = OperationResponse(
+            OperationResponse.SUCCEED, None
+        )
+
+        # arrange_2
         client = Client(self.auth_source, self.data_source)
         a = client.login(correct_login, correct_password)
 
         # act
         result = client.logout(a)
 
         # assert
         assert result is True, "Logout not succeed but it tends to be so"
 
-    @pytest.mark.parametrize("exception_code", [
-        OperationResponse.CONNECTION_ERROR,
-        OperationResponse.UNDEFINED_ERROR,
-    ])
+    @pytest.mark.parametrize(
+        "exception_code",
+        [
+            OperationResponse.CONNECTION_ERROR,
+            OperationResponse.UNDEFINED_ERROR,
+        ],
+    )
     def test_client_logout_exceptions(self, exception_code):
         # arrange
         correct_login = "someLogin"
         correct_password = "somePassword"
         encoded_password = AccountManager.get_encoded_password(correct_password)
         session_id = 1
 
         # record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
         self.auth_source.logout.return_value = OperationResponse(exception_code, None)
 
-        #arrange_2
+        # arrange_2
         client = Client(self.auth_source, self.data_source)
         a = client.login(correct_login, correct_password)
 
         # act
         with pytest.raises(OperationException) as exc_info:
-            client.logout(a), f"Exception not thrown for logout after some server code({OperationResponse.code_to_error_message(exception_code)})"
+            client.logout(
+                a
+            ), f"Exception not thrown for logout after some server code({OperationResponse.code_to_error_message(exception_code)})"
 
         # assert
         exc = exc_info.value
-        assert exc.response is not None, "Exception responce object is null after incorrect login"
-        assert exc.response.code == exception_code, "Exception code is not relevant to server answer"
+        assert (
+            exc.response is not None
+        ), "Exception responce object is null after incorrect login"
+        assert (
+            exc.response.code == exception_code
+        ), "Exception code is not relevant to server answer"
 
     def test_client_double_logout_logged_success(self):
-        #arrange
-        correct_login = "someLogin"
-        correct_password = "somePassword"
-        encoded_password = AccountManager.get_encoded_password(correct_password)  # Предположим, что метод get_encoded_password имитирован или существует в классе (используется как есть)
-        session_id = 1
-
-        #record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
+        # arrange
+        correct_login = "someLogin"
+        correct_password = "somePassword"
+        encoded_password = AccountManager.get_encoded_password(
+            correct_password
+        )  # Предположим, что метод get_encoded_password имитирован или существует в классе (используется как есть)
+        session_id = 1
+
+        # record
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
         self.auth_source.logout.side_effect = [
             OperationResponse(OperationResponse.SUCCEED, None),
-            OperationResponse(OperationResponse.NOT_LOGGED, None)
+            OperationResponse(OperationResponse.NOT_LOGGED, None),
         ]
 
-        #arrange_2
+        # arrange_2
         client = Client(self.auth_source, self.data_source)
         account = client.login(correct_login, correct_password)
         client.logout(account)
 
-        #act
+        # act
         with pytest.raises(OperationException) as exc_info:
             client.logout(account)
 
         exc = exc_info.value
 
-        #assert
-        assert exc is not None, "second attempt logout is not resulted by non-empty exeption"
+        # assert
+        assert (
+            exc is not None
+        ), "second attempt logout is not resulted by non-empty exeption"
         assert exc.response is not None, "second attempt logout causes null response"
-        assert exc.response.code == OperationResponse.NOT_LOGGED, "second attempt logout causes non NOT LOGGER return code"
\ No newline at end of file
+        assert (
+            exc.response.code == OperationResponse.NOT_LOGGED
+        ), "second attempt logout causes non NOT LOGGER return code"
would reformat C:\Users\Windows 11 Pro\Documents\3 ����\����\task6\tests\ru\hse\client\TestServerlessClientIntegrationAuth.py
--- C:\Users\Windows 11 Pro\Documents\3 курс\ОКиТ\task6\tests\ru\hse\client\TestServerlessAccountManagerAuth.py	2026-12-13 18:15:01.220540+00:00
+++ C:\Users\Windows 11 Pro\Documents\3 курс\ОКиТ\task6\tests\ru\hse\client\TestServerlessAccountManagerAuth.py	2026-12-13 18:39:41.235086+00:00
@@ -13,183 +13,245 @@
     def setup_method(self):
         self.data_source = mock.create_autospec(IAccountDataSource)
         self.auth_source = mock.create_autospec(IAuthorizationSource)
 
     def test_login_success(self):
-        #arrange
+        # arrange
         correct_login = "user"
         correct_password = "somePassword"
         encoded_password = AccountManager.get_encoded_password(
-            correct_password)  # Предположим, что метод существует в классе или импортирован
-        correct_session = 1
-
-        #record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, correct_session)
-
-        #arrange_2
-        account_manager = AccountManager(self.auth_source, self.data_source)
-
-        #act
+            correct_password
+        )  # Предположим, что метод существует в классе или импортирован
+        correct_session = 1
+
+        # record
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, correct_session
+        )
+
+        # arrange_2
+        account_manager = AccountManager(self.auth_source, self.data_source)
+
+        # act
         account = account_manager.login(correct_login, correct_password)
 
-        #assert
+        # assert
         assert account is not None, "Account is null after succeed login"
         assert account.active_session == correct_session, "Account session is incorrect"
-        assert len(account_manager.get_exceptions()) == 0, "Exceptions should be empty after successful login"
+        assert (
+            len(account_manager.get_exceptions()) == 0
+        ), "Exceptions should be empty after successful login"
 
     def test_call_login_invalid_credentials(self):
-        #arrange
+        # arrange
         correct_login = "user"
         incorrect_password = "wrongPassword"  # Исправлено: должно отличаться от корректного пароля в коде Java (в оригинале оба были somePassword)
-        encodedIncorrect = AccountManager.get_encoded_password(incorrect_password) if hasattr(AccountManager,
-                                                                                              'get_encoded_password') else ""
-
-        #record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.NO_USER_INCORRECT_PASSWORD, None)
-
-        #arrange_2
-        account_manager = AccountManager(self.auth_source, self.data_source)
-
-        #act
+        encodedIncorrect = (
+            AccountManager.get_encoded_password(incorrect_password)
+            if hasattr(AccountManager, "get_encoded_password")
+            else ""
+        )
+
+        # record
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.NO_USER_INCORRECT_PASSWORD, None
+        )
+
+        # arrange_2
+        account_manager = AccountManager(self.auth_source, self.data_source)
+
+        # act
         account = account_manager.login(correct_login, incorrect_password)
         exceptions = account_manager.get_exceptions()
 
         if exceptions:
             exc = exceptions[0]
         else:
             exc = None
 
-        #assert
-        assert account is None, "Account is not null after login with invalid credentials"
-        assert len(exceptions) == 1, "AccountManager contains 0 or >1 exceptions after incorrect credentials login"
+        # assert
+        assert (
+            account is None
+        ), "Account is not null after login with invalid credentials"
+        assert (
+            len(exceptions) == 1
+        ), "AccountManager contains 0 or >1 exceptions after incorrect credentials login"
 
         if exc and isinstance(exc, OperationException):
             response = exc.response
-            assert response.code == OperationResponse.NO_USER_INCORRECT_PASSWORD, "Response code is not INCORRECT CREDENTIALS after incorrect credentials call for login"
-            assert response.body is None, "Response body is not null after incorrect credentials call of login"
+            assert (
+                response.code == OperationResponse.NO_USER_INCORRECT_PASSWORD
+            ), "Response code is not INCORRECT CREDENTIALS after incorrect credentials call for login"
+            assert (
+                response.body is None
+            ), "Response body is not null after incorrect credentials call of login"
         else:
-            raise AssertionError("Response is null after incorrect credentials call of login")
+            raise AssertionError(
+                "Response is null after incorrect credentials call of login"
+            )
 
     def test_call_login_already_logged_remote(self):
-        #arrange
+        # arrange
         correct_login = "user"
         incorrect_password = "somePassword"
         encodedIncorrect = "mocked_encoded"
         correct_session = 1
 
-        #record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.ALREADY_LOGGED, correct_session)
-
-        #arrange_2
-        account_manager = AccountManager(self.auth_source, self.data_source)
-
-        #act
+        # record
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.ALREADY_LOGGED, correct_session
+        )
+
+        # arrange_2
+        account_manager = AccountManager(self.auth_source, self.data_source)
+
+        # act
         account = account_manager.login(correct_login, incorrect_password)
         exceptions = account_manager.get_exceptions()
         exc = exceptions[0] if exceptions else None
 
         # Asserts
-        assert account is None, "Account не должен быть создан при уже существующей авторизации"
+        assert (
+            account is None
+        ), "Account не должен быть создан при уже существующей авторизации"
         assert len(exceptions) == 1, "Количество ошибок должно быть ровно 1"
-        assert isinstance(exc, OperationException), "Исключение должно быть типа OperationException"
-        assert exc.response.body == correct_session, f"Session_id в ответе отличается от {correct_session}"
-        assert exc.response.code == OperationResponse.ALREADY_LOGGED, "Неверный код ошибки ALREADY_LOGGED"
+        assert isinstance(
+            exc, OperationException
+        ), "Исключение должно быть типа OperationException"
+        assert (
+            exc.response.body == correct_session
+        ), f"Session_id в ответе отличается от {correct_session}"
+        assert (
+            exc.response.code == OperationResponse.ALREADY_LOGGED
+        ), "Неверный код ошибки ALREADY_LOGGED"
 
     def test_call_login_already_logged_local(self):
-        #arrange
+        # arrange
         correct_login = "user"
         incorrect_password = "somePassword"
         encodedIncorrect = "mocked_encoded"
         correct_session = 1
 
-        #record
+        # record
         self.auth_source.login.side_effect = [
             OperationResponse(OperationResponse.SUCCEED, correct_session),
-            OperationResponse(OperationResponse.ALREADY_LOGGED, correct_session)]
-
-        #arrange_2
+            OperationResponse(OperationResponse.ALREADY_LOGGED, correct_session),
+        ]
+
+        # arrange_2
         account_manager = AccountManager(self.auth_source, self.data_source)
         account_manager.login(correct_login, incorrect_password)
 
-        #act
+        # act
         account = account_manager.login(correct_login, incorrect_password)
         exceptions = account_manager.get_exceptions()
-        exc = exceptions[-1] if exceptions else None  # Последний exception после повторного вызова login
+        exc = (
+            exceptions[-1] if exceptions else None
+        )  # Последний exception после повторного вызова login
 
         # Asserts аналогичны предыдущему тесту с поправкой на локальный кеш:
-        assert account is None, "Account is not null after already logged state from local cache for login"
-        assert len(
-            exceptions) == 1, "AccountManager contains 0 or >1 errors after already logged state from local cache for login"
-        assert isinstance(exc,
-                          OperationException), "Response is null after already logged state from local cache for login"
-        assert exc.response.body == correct_session, "Response body is equal to already logged session after already logged state from local cache for login"
-        assert exc.response.code == OperationResponse.ALREADY_LOGGED, "Response code is not ALREADY LOGGED after already logged state from local cache for login"
-
-
-    #here
+        assert (
+            account is None
+        ), "Account is not null after already logged state from local cache for login"
+        assert (
+            len(exceptions) == 1
+        ), "AccountManager contains 0 or >1 errors after already logged state from local cache for login"
+        assert isinstance(
+            exc, OperationException
+        ), "Response is null after already logged state from local cache for login"
+        assert (
+            exc.response.body == correct_session
+        ), "Response body is equal to already logged session after already logged state from local cache for login"
+        assert (
+            exc.response.code == OperationResponse.ALREADY_LOGGED
+        ), "Response code is not ALREADY LOGGED after already logged state from local cache for login"
+
+    # here
     def test_logout_success(self):
         # arrange
         correct_login = "user"
         correct_password = "somePassword"
         encoded_password = AccountManager.get_encoded_password(correct_password)
         correct_session = 1
 
         # record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, correct_session)
-        self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, None)
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, correct_session
+        )
+        self.auth_source.logout.return_value = OperationResponse(
+            OperationResponse.SUCCEED, None
+        )
 
         # arrange_2
         account_manager = AccountManager(self.auth_source, self.data_source)
         account = account_manager.login(correct_login, correct_password)
 
         # act
         logout_result = account_manager.logout(account)
 
         # assert
-        assert logout_result is True, "False returned after succeed call of logout on correct state and credentials"
-        assert len(
-            account_manager.get_exceptions()) == 0, "Exceptions happens during succeed call of logout on correct state and credentials"
-
+        assert (
+            logout_result is True
+        ), "False returned after succeed call of logout on correct state and credentials"
+        assert (
+            len(account_manager.get_exceptions()) == 0
+        ), "Exceptions happens during succeed call of logout on correct state and credentials"
 
     def test_logout_not_logged_remote(self):
         # arrange
         correct_login = "user"
         correct_password = "somePassword"
         encoded_password = AccountManager.get_encoded_password(correct_password)
         correct_session = 1
 
         # record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, correct_session)
-        self.auth_source.logout.return_value = OperationResponse(OperationResponse.NOT_LOGGED, None)
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, correct_session
+        )
+        self.auth_source.logout.return_value = OperationResponse(
+            OperationResponse.NOT_LOGGED, None
+        )
 
         # arrange_2
         account_manager = AccountManager(self.auth_source, self.data_source)
         account = account_manager.login(correct_login, correct_password)
 
         # act
         logout_result = account_manager.logout(account)
         exc = account_manager.get_exceptions()[0]
 
         # assert
-        assert logout_result is False, "Logout result is true for not_logged code from remote server during logout"
-        assert len(
-            account_manager.get_exceptions()) == 1, "There are 0 or >1 exceptions for not_logged code from remote server during logout"
-        assert exc.response is not None, "Response is null for not_logged code from remote server during logout"
-        assert exc.response.body is None, "Response body is null for NOT LOGGED not_logged code from remote server during logout"
-        assert exc.response.code == OperationResponse.NOT_LOGGED, "Response code is not NOT LOGGED not_logged code from remote server during logout"
-
+        assert (
+            logout_result is False
+        ), "Logout result is true for not_logged code from remote server during logout"
+        assert (
+            len(account_manager.get_exceptions()) == 1
+        ), "There are 0 or >1 exceptions for not_logged code from remote server during logout"
+        assert (
+            exc.response is not None
+        ), "Response is null for not_logged code from remote server during logout"
+        assert (
+            exc.response.body is None
+        ), "Response body is null for NOT LOGGED not_logged code from remote server during logout"
+        assert (
+            exc.response.code == OperationResponse.NOT_LOGGED
+        ), "Response code is not NOT LOGGED not_logged code from remote server during logout"
 
     def test_logout_not_logged_local(self):
         # arrange
         correct_login = "user"
         correct_password = "somePassword"
         encoded_password = AccountManager.get_encoded_password(correct_password)
         correct_session = 1
 
         # record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, correct_session)
-        self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, None)
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, correct_session
+        )
+        self.auth_source.logout.return_value = OperationResponse(
+            OperationResponse.SUCCEED, None
+        )
 
         # arrange_2
         account_manager = AccountManager(self.auth_source, self.data_source)
         account = account_manager.login(correct_login, correct_password)
         account_manager.logout(account)  # First logout call
@@ -197,17 +259,25 @@
         # act
         logout_result = account_manager.logout(account)  # Second logout attempt
         exc = account_manager.get_exceptions()[0]
 
         # assert
-        assert logout_result is False, "Logout result is true for logout call with no account in cache"
-        assert len(
-            account_manager.get_exceptions()) == 1, "There are 0 or >1 exceptions for logout call with no account in cache"
-        assert exc.response is not None, "Response is null for logout call with no account in cache"
-        assert exc.response.body is None, "Response body is not null for logout call with no account in cache"
-        assert exc.response.code == OperationResponse.NOT_LOGGED, "Response code is not NOT LOGGED for logout call with no account in cache"
-
+        assert (
+            logout_result is False
+        ), "Logout result is true for logout call with no account in cache"
+        assert (
+            len(account_manager.get_exceptions()) == 1
+        ), "There are 0 or >1 exceptions for logout call with no account in cache"
+        assert (
+            exc.response is not None
+        ), "Response is null for logout call with no account in cache"
+        assert (
+            exc.response.body is None
+        ), "Response body is not null for logout call with no account in cache"
+        assert (
+            exc.response.code == OperationResponse.NOT_LOGGED
+        ), "Response code is not NOT LOGGED for logout call with no account in cache"
 
     def test_account_manager_init_null_argument_first(self):
         # arrange
         manager = None
         data_source = "some_data_source"  # Предполагаем, что dataSource передается как параметр в Java-версии
@@ -215,69 +285,91 @@
         # act
         with pytest.raises(OperationException) as excinfo:
             AccountManager(None, self.data_source)
 
         exc = excinfo.value
-        assert exc is not None, "Exception is null after account manager init with first null argument"
-        assert exc.response is not None, "Exception response is null after account manager init with first null argument"
-        assert exc.response.code == OperationResponse.NULL_ARGUMENT, \
-            "Exception response code is not NULL ARGUMENT after account manager init with first null argument"
-        assert exc.response.body is None, \
-            "Exception response body is not null after account manager init with first null argument"
-
+        assert (
+            exc is not None
+        ), "Exception is null after account manager init with first null argument"
+        assert (
+            exc.response is not None
+        ), "Exception response is null after account manager init with first null argument"
+        assert (
+            exc.response.code == OperationResponse.NULL_ARGUMENT
+        ), "Exception response code is not NULL ARGUMENT after account manager init with first null argument"
+        assert (
+            exc.response.body is None
+        ), "Exception response body is not null after account manager init with first null argument"
 
     def test_account_manager_init_null_argument_second(self):
         # arrange
         # act
         with pytest.raises(OperationException) as excinfo:
             AccountManager(self.auth_source, None)
 
         exc = excinfo.value
-        assert exc is not None, "Exception is null after account manager init with second null argument"
-        assert exc.response is not None, "Exception response is null after account manager init with second null argument"
-        assert exc.response.code == OperationResponse.NULL_ARGUMENT, \
-            "Exception response code is not NULL ARGUMENT after account manager init with second null argument"
-        assert exc.response.body is None, \
-            "Exception response body is not null after account manager init with second null argument"
-
+        assert (
+            exc is not None
+        ), "Exception is null after account manager init with second null argument"
+        assert (
+            exc.response is not None
+        ), "Exception response is null after account manager init with second null argument"
+        assert (
+            exc.response.code == OperationResponse.NULL_ARGUMENT
+        ), "Exception response code is not NULL ARGUMENT after account manager init with second null argument"
+        assert (
+            exc.response.body is None
+        ), "Exception response body is not null after account manager init with second null argument"
 
     def test_account_manager_init_null_argument_both(self):
         # arrange
         # act
         with pytest.raises(OperationException) as excinfo:
             AccountManager(None, None)
 
         exc = excinfo.value
-        assert exc is not None, "Exception is null after account manager init with both null arguments"
-        assert exc.response is not None, "Exception response is null after account manager init with both null arguments"
-        assert exc.response.code == OperationResponse.NULL_ARGUMENT, \
-            "Exception response code is not NULL ARGUMENT after account manager init with both null arguments"
-        assert exc.response.body is None, \
-            "Exception response body is not null after account manager init with both null arguments"
-
+        assert (
+            exc is not None
+        ), "Exception is null after account manager init with both null arguments"
+        assert (
+            exc.response is not None
+        ), "Exception response is null after account manager init with both null arguments"
+        assert (
+            exc.response.code == OperationResponse.NULL_ARGUMENT
+        ), "Exception response code is not NULL ARGUMENT after account manager init with both null arguments"
+        assert (
+            exc.response.body is None
+        ), "Exception response body is not null after account manager init with both null arguments"
 
     # Тесты для login с null аргументами
     def test_login_null_argument_first(self):
         # arrange
         account_manager = AccountManager(self.auth_source, self.data_source)
 
         # act
         account = account_manager.login(None, "password")
-        exceptions = account_manager.get_exceptions()  # Предполагаем метод get_exceptions() вместо Java-коллекции
+        exceptions = (
+            account_manager.get_exceptions()
+        )  # Предполагаем метод get_exceptions() вместо Java-коллекции
         exc = exceptions[0] if exceptions else None
 
         # Assert
-        assert account is None, "Account is not null after login call with first null argument"
-        assert len(exceptions) == 1, \
-            "There are 0 or >1 exceptions after login call with first null argument"
-        assert exc.response is not None, \
-            "Exception response is null after login call with first null argument"
-        assert exc.response.code == OperationResponse.NULL_ARGUMENT, \
-            "Exception response code is not NULL ARGUMENT after login call with first null argument"
-        assert exc.response.body is None, \
-            "Exception response body is not null after login call with first null argument"
-
+        assert (
+            account is None
+        ), "Account is not null after login call with first null argument"
+        assert (
+            len(exceptions) == 1
+        ), "There are 0 or >1 exceptions after login call with first null argument"
+        assert (
+            exc.response is not None
+        ), "Exception response is null after login call with first null argument"
+        assert (
+            exc.response.code == OperationResponse.NULL_ARGUMENT
+        ), "Exception response code is not NULL ARGUMENT after login call with first null argument"
+        assert (
+            exc.response.body is None
+        ), "Exception response body is not null after login call with first null argument"
 
     def test_login_null_argument_second(self):
         # arrange
         account_manager = AccountManager(self.auth_source, self.data_source)
 
@@ -285,16 +377,25 @@
         account = account_manager.login("user1", None)
         exceptions = account_manager.get_exceptions()
         exc = exceptions[0] if exceptions else None
 
         # assert
-        assert account is None, "Account is not null after login call with second null argument"
-        assert len(exceptions) == 1, "There are 0 or >1 exceptions after login call with second null argument"
-        assert exc.response is not None, "Exception response is null after login call with second null argument"
-        assert exc.response.code == OperationResponse.NULL_ARGUMENT, "Exception response code is not NULL ARGUMENT after login call with second null argument"
-        assert exc.response.body is None, "Exception response body is not null after login call with second null argument"
-
+        assert (
+            account is None
+        ), "Account is not null after login call with second null argument"
+        assert (
+            len(exceptions) == 1
+        ), "There are 0 or >1 exceptions after login call with second null argument"
+        assert (
+            exc.response is not None
+        ), "Exception response is null after login call with second null argument"
+        assert (
+            exc.response.code == OperationResponse.NULL_ARGUMENT
+        ), "Exception response code is not NULL ARGUMENT after login call with second null argument"
+        assert (
+            exc.response.body is None
+        ), "Exception response body is not null after login call with second null argument"
 
     def test_logout_null_account(self):
         # arrange
         account_manager = AccountManager(self.auth_source, self.data_source)
 
@@ -302,16 +403,25 @@
         logout_result = account_manager.logout(None)
         exceptions = account_manager.get_exceptions()
         exc = exceptions[0] if exceptions else None
 
         # assert
-        assert not logout_result, "Logout result is true after logout call with null argument"
-        assert len(exceptions) == 1, "There are 0 or >1 exceptions after logout call with null argument"
-        assert exc.response is not None, "Exception response is null after logout call with null argument"
-        assert exc.response.code == OperationResponse.NULL_ARGUMENT, "Exception response code is not NULL ARGUMENT after logout call with null argument"
-        assert exc.response.body is None, "Exception response body is not null after logout call with null argument"
-
+        assert (
+            not logout_result
+        ), "Logout result is true after logout call with null argument"
+        assert (
+            len(exceptions) == 1
+        ), "There are 0 or >1 exceptions after logout call with null argument"
+        assert (
+            exc.response is not None
+        ), "Exception response is null after logout call with null argument"
+        assert (
+            exc.response.code == OperationResponse.NULL_ARGUMENT
+        ), "Exception response code is not NULL ARGUMENT after logout call with null argument"
+        assert (
+            exc.response.body is None
+        ), "Exception response body is not null after logout call with null argument"
 
     def test_logout_incorrect_session(self):
         # arrange
         correct_login = "user"
         correct_password = "somePassword"
@@ -319,12 +429,16 @@
         correct_session = 1
         incorrect_session = 9
         delta_correct_deposit = 100.0
 
         # record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, correct_session)
-        self.auth_source.logout.return_value = OperationResponse(OperationResponse.INCORRECT_SESSION, None)
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, correct_session
+        )
+        self.auth_source.logout.return_value = OperationResponse(
+            OperationResponse.INCORRECT_SESSION, None
+        )
 
         # arrange_2
         account_manager = AccountManager(self.auth_source, self.data_source)
         account = account_manager.login(correct_login, correct_password)
         account.active_session = incorrect_session  # assuming activeSession is named as active_session in Python
@@ -333,10 +447,20 @@
         logout_result = account_manager.logout(account)
         exceptions = account_manager.get_exceptions()
         exc = exceptions[0] if exceptions else None
 
         # assert
-        assert not logout_result, "logout result is true for logout call with server answer INCORRECT SESSION"
-        assert len(exceptions) == 1, "There are 0 or >1 exceptions for logout call with server answer INCORRECT SESSION"
-        assert exc.response is not None, "Exception response is null for logout call with server answer INCORRECT SESSION"
-        assert exc.response.code == OperationResponse.INCORRECT_SESSION, "Exception response code is not INCORRECT SESSION for logout call with server answer INCORRECT SESSION"
-        assert exc.response.body is None, "Exception response body is not null for logout call with server answer INCORRECT SESSION"
+        assert (
+            not logout_result
+        ), "logout result is true for logout call with server answer INCORRECT SESSION"
+        assert (
+            len(exceptions) == 1
+        ), "There are 0 or >1 exceptions for logout call with server answer INCORRECT SESSION"
+        assert (
+            exc.response is not None
+        ), "Exception response is null for logout call with server answer INCORRECT SESSION"
+        assert (
+            exc.response.code == OperationResponse.INCORRECT_SESSION
+        ), "Exception response code is not INCORRECT SESSION for logout call with server answer INCORRECT SESSION"
+        assert (
+            exc.response.body is None
+        ), "Exception response body is not null for logout call with server answer INCORRECT SESSION"
would reformat C:\Users\Windows 11 Pro\Documents\3 ����\����\task6\tests\ru\hse\client\TestServerlessAccountManagerAuth.py
--- C:\Users\Windows 11 Pro\Documents\3 курс\ОКиТ\task6\tests\ru\hse\client\TestServerlessClientIntegrationData.py	2026-12-13 18:15:01.236540+00:00
+++ C:\Users\Windows 11 Pro\Documents\3 курс\ОКиТ\task6\tests\ru\hse\client\TestServerlessClientIntegrationData.py	2026-12-13 18:39:41.333260+00:00
@@ -1,6 +1,5 @@
-
 import pytest
 from unittest import mock
 
 from ru.hse.OperationException import OperationException
 from ru.hse.client.Client import Client
@@ -14,170 +13,227 @@
     def setup_method(self):
         self.data_source = mock.create_autospec(IAccountDataSource)
         self.auth_source = mock.create_autospec(IAuthorizationSource)
 
     def test_client_get_balance_correct_success(self):
-        #arrange
-        correct_login = "someLogin"
-        correct_password = "somePassword"
-        encoded_password = AccountManager.get_encoded_password(correct_password)
-        session_id = 1
-        start_balance = 0.0
-
-        #record (имитируем поведение)
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-        self.data_source.get_balance.return_value = OperationResponse(OperationResponse.SUCCEED, start_balance)
-
-        #arrange_2
-        client = Client(self.auth_source, self.data_source)
-        a = client.login(correct_login, correct_password)
-
-        #act
-        ret_balance = Client.get_balance(a)  # сохраняем оригинальное имя метода getBalance в camelCase как есть
-
-        #assert (сохраняем оригинальный текст)
+        # arrange
+        correct_login = "someLogin"
+        correct_password = "somePassword"
+        encoded_password = AccountManager.get_encoded_password(correct_password)
+        session_id = 1
+        start_balance = 0.0
+
+        # record (имитируем поведение)
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+        self.data_source.get_balance.return_value = OperationResponse(
+            OperationResponse.SUCCEED, start_balance
+        )
+
+        # arrange_2
+        client = Client(self.auth_source, self.data_source)
+        a = client.login(correct_login, correct_password)
+
+        # act
+        ret_balance = Client.get_balance(
+            a
+        )  # сохраняем оригинальное имя метода getBalance в camelCase как есть
+
+        # assert (сохраняем оригинальный текст)
         assert start_balance == ret_balance, "Start balance not equal to expected one"
 
     def test_client_get_balance_local_not_logged_exceptions(self):
-        #arrange
-        correct_login = "someLogin"
-        correct_password = "somePassword"
-        encoded_password = AccountManager.get_encoded_password(correct_password)
-        session_id = 1
-        start_balance = 0.0
-
-        #record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-        self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, None)
-        self.data_source.get_balance.return_value = OperationResponse(OperationResponse.NOT_LOGGED, start_balance)
-
-        #arrange_2
+        # arrange
+        correct_login = "someLogin"
+        correct_password = "somePassword"
+        encoded_password = AccountManager.get_encoded_password(correct_password)
+        session_id = 1
+        start_balance = 0.0
+
+        # record
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+        self.auth_source.logout.return_value = OperationResponse(
+            OperationResponse.SUCCEED, None
+        )
+        self.data_source.get_balance.return_value = OperationResponse(
+            OperationResponse.NOT_LOGGED, start_balance
+        )
+
+        # arrange_2
         client = Client(self.auth_source, self.data_source)
         a = client.login(correct_login, correct_password)
         client.logout(a)
 
-        #act & assert (сохраняем оригинальный текст с Java-шаблонами)
+        # act & assert (сохраняем оригинальный текст с Java-шаблонами)
         with pytest.raises(OperationException) as excinfo:
             Client.get_balance(
-                a), "Exception not thrown for getBalance after some server code(" + OperationResponse.code_to_error_message(
-                OperationResponse.NOT_LOGGED) + ")"
+                a
+            ), "Exception not thrown for getBalance after some server code(" + OperationResponse.code_to_error_message(
+                OperationResponse.NOT_LOGGED
+            ) + ")"
         exc = excinfo.value
 
-        #assert (сохраняем оригинальный текст)
-        assert exc.response is not None, "Exception responce is null during incorrect getBalance"
-        assert exc.response.code == OperationResponse.NOT_LOGGED, "Exception code is not relevant to server answer during incorrect getBalance"
-
-    @pytest.mark.parametrize("exception_code", [
-        OperationResponse.NOT_LOGGED,
-        OperationResponse.CONNECTION_ERROR,
-        OperationResponse.UNDEFINED_ERROR
-    ])
+        # assert (сохраняем оригинальный текст)
+        assert (
+            exc.response is not None
+        ), "Exception responce is null during incorrect getBalance"
+        assert (
+            exc.response.code == OperationResponse.NOT_LOGGED
+        ), "Exception code is not relevant to server answer during incorrect getBalance"
+
+    @pytest.mark.parametrize(
+        "exception_code",
+        [
+            OperationResponse.NOT_LOGGED,
+            OperationResponse.CONNECTION_ERROR,
+            OperationResponse.UNDEFINED_ERROR,
+        ],
+    )
     def test_client_get_balance_exceptions(self, exception_code):
-        #arrange
-        correct_login = "someLogin"
-        correct_password = "somePassword"
-        encoded_password = AccountManager.get_encoded_password(correct_password)
-        session_id = 1
-        start_balance = 0.0
-
-        #record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-        self.data_source.get_balance.return_value = OperationResponse(exception_code, start_balance)
-
-        #arrange_2
-        client = Client(self.auth_source, self.data_source)
-        a = client.login(correct_login, correct_password)
-
-        #act & assert (сохраняем оригинальный текст с Java-шаблонами и параметризацию)
+        # arrange
+        correct_login = "someLogin"
+        correct_password = "somePassword"
+        encoded_password = AccountManager.get_encoded_password(correct_password)
+        session_id = 1
+        start_balance = 0.0
+
+        # record
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+        self.data_source.get_balance.return_value = OperationResponse(
+            exception_code, start_balance
+        )
+
+        # arrange_2
+        client = Client(self.auth_source, self.data_source)
+        a = client.login(correct_login, correct_password)
+
+        # act & assert (сохраняем оригинальный текст с Java-шаблонами и параметризацию)
         with pytest.raises(OperationException) as excinfo:
             Client.get_balance(
-                a), "Exception not thrown for getBalance after some server code(" + OperationResponse.code_to_error_message(
-                exception_code) + ")"
+                a
+            ), "Exception not thrown for getBalance after some server code(" + OperationResponse.code_to_error_message(
+                exception_code
+            ) + ")"
         exc = excinfo.value
 
-        #assert (сохраняем оригинальный текст)
+        # assert (сохраняем оригинальный текст)
         error_message = OperationResponse.code_to_error_message(
-            exception_code)  # сохраняем оригинальное имя метода codeToErrorMessage как есть
-        assert exc.response is not None, f"Exception responce is null during exceptio({error_message}) on getBalance"
-        assert exc.response.code == exception_code, f"Exception code is not relevant to server answer during exceptio({error_message}) on getBalance"
+            exception_code
+        )  # сохраняем оригинальное имя метода codeToErrorMessage как есть
+        assert (
+            exc.response is not None
+        ), f"Exception responce is null during exceptio({error_message}) on getBalance"
+        assert (
+            exc.response.code == exception_code
+        ), f"Exception code is not relevant to server answer during exceptio({error_message}) on getBalance"
 
     def test_client_deposit_correct_success(self):
-        #arrange
+        # arrange
         correct_login = "someLogin"
         correct_password = "somePassword"
         encoded_password = AccountManager.get_encoded_password(correct_password)
         session_id = 1
         delta_correct_deposit = 100.0
 
-        #record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-        self.data_source.deposit.return_value = OperationResponse(OperationResponse.SUCCEED, delta_correct_deposit)
-
-        #arrange_2
-        client = Client(self.auth_source, self.data_source)
-        a = client.login(correct_login, correct_password)
-
-        #act
+        # record
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+        self.data_source.deposit.return_value = OperationResponse(
+            OperationResponse.SUCCEED, delta_correct_deposit
+        )
+
+        # arrange_2
+        client = Client(self.auth_source, self.data_source)
+        a = client.login(correct_login, correct_password)
+
+        # act
         ret_balance = client.deposit(a, delta_correct_deposit)
 
-        #assert
-        assert ret_balance == delta_correct_deposit, "returned balance after correct deposit not equal to expected one"
+        # assert
+        assert (
+            ret_balance == delta_correct_deposit
+        ), "returned balance after correct deposit not equal to expected one"
 
     def test_client_deposit_correct_get_balance_test_success(self):
-        #arrange
+        # arrange
         correct_login = "someLogin"
         correct_password = "somePassword"
         encoded_password = AccountManager.get_encoded_password(correct_password)
         session_id = 1
         delta_correct_deposit = 100.0
 
-        #record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-        self.data_source.deposit.return_value = OperationResponse(OperationResponse.SUCCEED, delta_correct_deposit)
-        self.data_source.get_balance.return_value = OperationResponse(OperationResponse.SUCCEED, delta_correct_deposit)
-
-        #arrange_2
+        # record
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+        self.data_source.deposit.return_value = OperationResponse(
+            OperationResponse.SUCCEED, delta_correct_deposit
+        )
+        self.data_source.get_balance.return_value = OperationResponse(
+            OperationResponse.SUCCEED, delta_correct_deposit
+        )
+
+        # arrange_2
         client = Client(self.auth_source, self.data_source)
         a = client.login(correct_login, correct_password)
         client.deposit(a, delta_correct_deposit)  # act part of deposit
 
-        #act for get balance
+        # act for get balance
         ret_balance = client.get_balance(a)
 
-        #assert
-        assert ret_balance == delta_correct_deposit, "getBalance after correct deposit not equal to expected one"
+        # assert
+        assert (
+            ret_balance == delta_correct_deposit
+        ), "getBalance after correct deposit not equal to expected one"
 
     def test_client_deposit_local_not_logged_exception(self):
-        #arrange
+        # arrange
         correct_login = "someLogin"
         correct_password = "somePassword"
         encoded_password = AccountManager.get_encoded_password(correct_password)
         session_id = 1
         start_balance = 0.0
         delta_correct_deposit = 100.0
 
-        #record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-        self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, None)
-        self.data_source.deposit.return_value = OperationResponse(OperationResponse.NOT_LOGGED, None)
-
-        #arrange_2
+        # record
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+        self.auth_source.logout.return_value = OperationResponse(
+            OperationResponse.SUCCEED, None
+        )
+        self.data_source.deposit.return_value = OperationResponse(
+            OperationResponse.NOT_LOGGED, None
+        )
+
+        # arrange_2
         client = Client(self.auth_source, self.data_source)
         a = client.login(correct_login, correct_password)
         client.logout(a)  # perform logout
 
-        #act
+        # act
         with pytest.raises(OperationException) as excinfo:
-            client.deposit(a,
-                           delta_correct_deposit), "Exception not thrown for deposit after some server code(" + OperationResponse.code_to_error_message(
-                OperationResponse.NOT_LOGGED) + ")"
+            client.deposit(
+                a, delta_correct_deposit
+            ), "Exception not thrown for deposit after some server code(" + OperationResponse.code_to_error_message(
+                OperationResponse.NOT_LOGGED
+            ) + ")"
         exc = excinfo.value
 
-        #assert
-        assert exc.response is not None, "Exception responce is null for exception on incorrect deposit"
-        assert exc.response.code == OperationResponse.NOT_LOGGED, (
-            "Exception code is not relevant to server answer for exception on incorrect deposit")
+        # assert
+        assert (
+            exc.response is not None
+        ), "Exception responce is null for exception on incorrect deposit"
+        assert (
+            exc.response.code == OperationResponse.NOT_LOGGED
+        ), "Exception code is not relevant to server answer for exception on incorrect deposit"
 
     def test_client_deposit_not_logged_exception_get_balance(self):
         # arrange
         correct_login = "someLogin"
         correct_password = "somePassword"
@@ -185,15 +241,25 @@
         session_id = 1
         start_balance = 0.0
         delta_correct_deposit = 100.0
 
         # record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-        self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, None)
-        self.data_source.deposit.return_value = OperationResponse(OperationResponse.NOT_LOGGED, None)
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-        self.data_source.get_balance.return_value = OperationResponse(OperationResponse.SUCCEED, start_balance)
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+        self.auth_source.logout.return_value = OperationResponse(
+            OperationResponse.SUCCEED, None
+        )
+        self.data_source.deposit.return_value = OperationResponse(
+            OperationResponse.NOT_LOGGED, None
+        )
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+        self.data_source.get_balance.return_value = OperationResponse(
+            OperationResponse.SUCCEED, start_balance
+        )
 
         # arrange_2
         client = Client(self.auth_source, self.data_source)
         a = client.login(correct_login, correct_password)
         client.logout(a)
@@ -207,47 +273,60 @@
 
         # act
         balance_after = Client.get_balance(a)
 
         # assert
-        assert start_balance == balance_after, "After not logged deposit balance was changed"
-
-    @pytest.mark.parametrize("exception_code", [
-        OperationResponse.NOT_LOGGED,
-        OperationResponse.CONNECTION_ERROR,
-        OperationResponse.UNDEFINED_ERROR,
-    ])
+        assert (
+            start_balance == balance_after
+        ), "After not logged deposit balance was changed"
+
+    @pytest.mark.parametrize(
+        "exception_code",
+        [
+            OperationResponse.NOT_LOGGED,
+            OperationResponse.CONNECTION_ERROR,
+            OperationResponse.UNDEFINED_ERROR,
+        ],
+    )
     def test_client_deposit_exceptions(self, exception_code):
         # arrange
         correct_login = "someLogin"
         correct_password = "somePassword"
         encoded_password = AccountManager.get_encoded_password(correct_password)
         session_id = 1
         delta_correct_deposit = 100.0
 
         # record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
         self.data_source.deposit.return_value = OperationResponse(exception_code, None)
 
         # arrange_2
         client = Client(self.auth_source, self.data_source)
         a = client.login(correct_login, correct_password)
 
         # act
         with pytest.raises(OperationException) as excinfo:
-            Client.deposit(a, delta_correct_deposit), \
-                f"Exception not thrown for deposit after some server code({OperationResponse.code_to_error_message(exception_code)})"
+            Client.deposit(
+                a, delta_correct_deposit
+            ), f"Exception not thrown for deposit after some server code({OperationResponse.code_to_error_message(exception_code)})"
 
         exc = excinfo.value
         # assert
-        assert exception_code == exc.response.code, "Exception code is not relevant to server answer"
-
-    @pytest.mark.parametrize("exception_code", [
-        OperationResponse.NOT_LOGGED,
-        OperationResponse.CONNECTION_ERROR,
-        OperationResponse.UNDEFINED_ERROR,
-    ])
+        assert (
+            exception_code == exc.response.code
+        ), "Exception code is not relevant to server answer"
+
+    @pytest.mark.parametrize(
+        "exception_code",
+        [
+            OperationResponse.NOT_LOGGED,
+            OperationResponse.CONNECTION_ERROR,
+            OperationResponse.UNDEFINED_ERROR,
+        ],
+    )
     def test_client_deposit_exceptions_get_balance(self, exception_code):
         # arrange
         correct_login = "someLogin"
         correct_password = "somePassword"
         encoded_password = AccountManager.get_encoded_password(correct_password)
@@ -256,15 +335,19 @@
         delta_correct_deposit = 100.0
 
         # record
         self.auth_source.login.side_effect = [
             OperationResponse(OperationResponse.SUCCEED, session_id),
-            OperationResponse(OperationResponse.SUCCEED, session_id)
+            OperationResponse(OperationResponse.SUCCEED, session_id),
         ]
         self.data_source.deposit.return_value = OperationResponse(exception_code, None)
-        self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-        self.data_source.get_balance.return_value = OperationResponse(OperationResponse.SUCCEED, start_balance)
+        self.auth_source.logout.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+        self.data_source.get_balance.return_value = OperationResponse(
+            OperationResponse.SUCCEED, start_balance
+        )
 
         # arrange_2
         client = Client(self.auth_source, self.data_source)
         a = client.login(correct_login, correct_password)
         client.logout(a)
@@ -276,24 +359,29 @@
 
         # act
         balance_after_deposit = Client.get_balance(a)
 
         # assert
-        assert start_balance == balance_after_deposit, "After unsucceed not logged deposit balance was changed"
+        assert (
+            start_balance == balance_after_deposit
+        ), "After unsucceed not logged deposit balance was changed"
 
     def test_withdraw_no_money(self):
         # arrange
         correct_login = "someLogin"
         correct_password = "somePassword"
         session_id = 1
         more_balance_withdraw = 100.0
         initial_balance = 50.0
 
         # record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-        self.data_source.withdraw.return_value = OperationResponse(OperationResponse.NO_MONEY,
-                                                                     initial_balance)  # Предполагаем метод "withdrawal" вместо "withdraw"
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+        self.data_source.withdraw.return_value = OperationResponse(
+            OperationResponse.NO_MONEY, initial_balance
+        )  # Предполагаем метод "withdrawal" вместо "withdraw"
 
         # arrange_2
         client = Client(self.auth_source, self.data_source)
         account = client.login(correct_login, correct_password)
 
@@ -301,171 +389,225 @@
         with pytest.raises(OperationException) as excinfo:
             Client.withdraw(account, more_balance_withdraw)
         exception = excinfo.value
 
         # assert
-        assert exception.response is not None, "Response is null for no-money call of withdraw"
-        assert exception.response.code == OperationResponse.NO_MONEY, "Return code is not NO MONEY for no-money call of withdraw"
-        assert exception.response.body == initial_balance, "Response body does not contain initial balance for no-money call of withdraw"
+        assert (
+            exception.response is not None
+        ), "Response is null for no-money call of withdraw"
+        assert (
+            exception.response.code == OperationResponse.NO_MONEY
+        ), "Return code is not NO MONEY for no-money call of withdraw"
+        assert (
+            exception.response.body == initial_balance
+        ), "Response body does not contain initial balance for no-money call of withdraw"
 
     def test_withdraw_successful(self):
         # arrange
         correct_login = "someLogin"
         correct_password = "somePassword"
         session_id = 1
         deposit_amount = 500.0
         withdraw_amount = 200.0
 
         # record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-        self.data_source.deposit.return_value = OperationResponse(OperationResponse.SUCCEED, deposit_amount)
-        self.data_source.withdraw.return_value = OperationResponse(OperationResponse.SUCCEED,
-                                                                   deposit_amount - withdraw_amount)
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+        self.data_source.deposit.return_value = OperationResponse(
+            OperationResponse.SUCCEED, deposit_amount
+        )
+        self.data_source.withdraw.return_value = OperationResponse(
+            OperationResponse.SUCCEED, deposit_amount - withdraw_amount
+        )
 
         # arrange_2
         client = Client(self.auth_source, self.data_source)
         account = client.login(correct_login, correct_password)
         Client.deposit(account, deposit_amount)
 
         # act
         actual_balance = Client.withdraw(account, withdraw_amount)
 
         # assert
-        assert actual_balance == deposit_amount - withdraw_amount, "Incorrect balance after successful withdraw"
+        assert (
+            actual_balance == deposit_amount - withdraw_amount
+        ), "Incorrect balance after successful withdraw"
 
     def test_withdraw_correct_balance_success(self):
-        #arrange
+        # arrange
         correct_login = "someLogin"
         correct_password = "somePassword"
         encoded_password = AccountManager.get_encoded_password(
-            correct_password)  # Замените на актуальную реализацию получения хеша пароля
+            correct_password
+        )  # Замените на актуальную реализацию получения хеша пароля
         session_id = 1
         start_balance = 0.0
         delta_withdraw = 100.0
         delta_deposit = 100.0
 
-        #record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-        self.data_source.deposit.return_value = OperationResponse(OperationResponse.SUCCEED, delta_deposit)
-        self.data_source.withdraw.return_value = OperationResponse(OperationResponse.SUCCEED,
-                                                                   delta_deposit - delta_withdraw)
-        self.data_source.get_balance.return_value = OperationResponse(OperationResponse.SUCCEED,
-                                                                     delta_deposit - delta_withdraw)
-
-        #arrange_2
+        # record
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+        self.data_source.deposit.return_value = OperationResponse(
+            OperationResponse.SUCCEED, delta_deposit
+        )
+        self.data_source.withdraw.return_value = OperationResponse(
+            OperationResponse.SUCCEED, delta_deposit - delta_withdraw
+        )
+        self.data_source.get_balance.return_value = OperationResponse(
+            OperationResponse.SUCCEED, delta_deposit - delta_withdraw
+        )
+
+        # arrange_2
         client = Client(self.auth_source, self.data_source)
         account = client.login(correct_login, correct_password)
         Client.deposit(account, delta_deposit)
         Client.withdraw(account, delta_withdraw)
 
-        #act
+        # act
         ret_balance = Client.get_balance(account)
 
-        #assert (сохранён оригинальный assert-текст)
+        # assert (сохранён оригинальный assert-текст)
         assert ret_balance == (
-                    delta_deposit - delta_withdraw), "getBalance after correct withdraw not equal to expected one"
+            delta_deposit - delta_withdraw
+        ), "getBalance after correct withdraw not equal to expected one"
 
     def test_withdraw_not_logged_exception(self):
-        #arrange
+        # arrange
         correct_login = "someLogin"
         correct_password = "somePassword"
         encoded_password = AccountManager.get_encoded_password(correct_password)
         session_id = 1
         delta_withdraw = 100.0
 
-        #record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-        self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, None)
-        self.data_source.withdraw.return_value = OperationResponse(OperationResponse.NOT_LOGGED, None)
-
-        #arrange_2
+        # record
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+        self.auth_source.logout.return_value = OperationResponse(
+            OperationResponse.SUCCEED, None
+        )
+        self.data_source.withdraw.return_value = OperationResponse(
+            OperationResponse.NOT_LOGGED, None
+        )
+
+        # arrange_2
         client = Client(self.auth_source, self.data_source)
         account = client.login(correct_login, correct_password)
         client.logout(account)
 
-        #act
+        # act
         with pytest.raises(OperationException) as excinfo:
-            Client.withdraw(account, delta_withdraw), \
-                f"Exception not thrown for withdraw after some server code({OperationResponse.code_to_error_message(OperationResponse.NOT_LOGGED)})"
+            Client.withdraw(
+                account, delta_withdraw
+            ), f"Exception not thrown for withdraw after some server code({OperationResponse.code_to_error_message(OperationResponse.NOT_LOGGED)})"
         exc = excinfo.value
 
-        #assert
-        assert exc.response is not None, "Exception responce is null after exception(\"+OperationResponse.codeToErrorMessage(OperationResponse.NOT_LOGGED)+\") for withdraw"
-        assert exc.response.code == OperationResponse.NOT_LOGGED, \
-            "Exception code is not relevant to server answer after exception(\"+OperationResponse.codeToErrorMessage(OperationResponse.NOT_LOGGED)+\") for withdraw"
+        # assert
+        assert (
+            exc.response is not None
+        ), 'Exception responce is null after exception("+OperationResponse.codeToErrorMessage(OperationResponse.NOT_LOGGED)+") for withdraw'
+        assert (
+            exc.response.code == OperationResponse.NOT_LOGGED
+        ), 'Exception code is not relevant to server answer after exception("+OperationResponse.codeToErrorMessage(OperationResponse.NOT_LOGGED)+") for withdraw'
 
     def test_withdraw_not_logged_get_balance(self):
-        #arrange
+        # arrange
         correct_login = "someLogin"
         correct_password = "somePassword"
         encoded_password = AccountManager.get_encoded_password(correct_password)
         session_id = 1
         start_balance = 0.0
         delta_withdraw = 100.0
 
-        #record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-        self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, None)
-        self.data_source.withdraw.return_value = OperationResponse(OperationResponse.NOT_LOGGED, None)
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-        self.data_source.get_balance.return_value = OperationResponse(OperationResponse.SUCCEED, start_balance)
-
-        #arrange_2
+        # record
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+        self.auth_source.logout.return_value = OperationResponse(
+            OperationResponse.SUCCEED, None
+        )
+        self.data_source.withdraw.return_value = OperationResponse(
+            OperationResponse.NOT_LOGGED, None
+        )
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+        self.data_source.get_balance.return_value = OperationResponse(
+            OperationResponse.SUCCEED, start_balance
+        )
+
+        # arrange_2
         client = Client(self.auth_source, self.data_source)
         account = client.login(correct_login, correct_password)
         client.logout(account)
         try:
             Client.withdraw(account, delta_withdraw)
         except OperationException as _:
             pass
         new_account = client.login(correct_login, correct_password)
 
-        #act
+        # act
         balance_after = Client.get_balance(new_account)
 
-        #assert
-        assert balance_after == start_balance, "After not logged withdraw balance was changed"
-
-    @pytest.mark.parametrize("exception_code", [
-        OperationResponse.NOT_LOGGED,
-        OperationResponse.CONNECTION_ERROR,
-        OperationResponse.UNDEFINED_ERROR,
-    ])
+        # assert
+        assert (
+            balance_after == start_balance
+        ), "After not logged withdraw balance was changed"
+
+    @pytest.mark.parametrize(
+        "exception_code",
+        [
+            OperationResponse.NOT_LOGGED,
+            OperationResponse.CONNECTION_ERROR,
+            OperationResponse.UNDEFINED_ERROR,
+        ],
+    )
     def test_client_withdraw_exceptions(self, exception_code):
         # arrange
         correct_login = "someLogin"
         correct_password = "somePassword"
         encoded_password = AccountManager.get_encoded_password(correct_password)
         session_id = 1
         start_balance = 0.0
         delta_correct_withdraw = 100.0
 
         # record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
         self.data_source.withdraw.return_value = OperationResponse(exception_code, None)
 
         # arrange_2
         client = Client(self.auth_source, self.data_source)
         a = client.login(correct_login, correct_password)
 
         # act
         with pytest.raises(OperationException) as excinfo:
-            Client.withdraw(a, delta_correct_withdraw), \
-                f"Exception not thrown for deposit after some server code({OperationResponse.code_to_error_message(exception_code)})"
+            Client.withdraw(
+                a, delta_correct_withdraw
+            ), f"Exception not thrown for deposit after some server code({OperationResponse.code_to_error_message(exception_code)})"
         exc = excinfo.value
 
         # assert
-        assert exc.response is not None, \
-            f"Exception response is null for withdraw after server code({OperationResponse.code_to_error_message(exception_code)})"
-        assert exc.response.code == exception_code, \
-            f"Exception code is not relevant to server answer for withdraw after server code({OperationResponse.code_to_error_message(exception_code)})"
-
-    @pytest.mark.parametrize("exception_code", [
-        OperationResponse.NOT_LOGGED,
-        OperationResponse.CONNECTION_ERROR,
-        OperationResponse.UNDEFINED_ERROR
-    ])
+        assert (
+            exc.response is not None
+        ), f"Exception response is null for withdraw after server code({OperationResponse.code_to_error_message(exception_code)})"
+        assert (
+            exc.response.code == exception_code
+        ), f"Exception code is not relevant to server answer for withdraw after server code({OperationResponse.code_to_error_message(exception_code)})"
+
+    @pytest.mark.parametrize(
+        "exception_code",
+        [
+            OperationResponse.NOT_LOGGED,
+            OperationResponse.CONNECTION_ERROR,
+            OperationResponse.UNDEFINED_ERROR,
+        ],
+    )
     def test_client_withdraw_exceptions_get_balance(self, exception_code):
         # arrange
         correct_login = "someLogin"
         correct_password = "somePassword"
         encoded_password = AccountManager.get_encoded_password(correct_password)
@@ -474,15 +616,19 @@
         delta_correct_withdraw = 100.0
 
         # record
         self.auth_source.login.side_effect = [
             OperationResponse(OperationResponse.SUCCEED, session_id),
-            OperationResponse(OperationResponse.SUCCEED, session_id)
+            OperationResponse(OperationResponse.SUCCEED, session_id),
         ]
-        self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
+        self.auth_source.logout.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
         self.data_source.withdraw.return_value = OperationResponse(exception_code, None)
-        self.data_source.get_balance.return_value = OperationResponse(OperationResponse.SUCCEED, start_balance)
+        self.data_source.get_balance.return_value = OperationResponse(
+            OperationResponse.SUCCEED, start_balance
+        )
 
         # Arrange_2
         client = Client(self.auth_source, self.data_source)
         a = client.login(correct_login, correct_password)
         client.logout(a)
@@ -494,7 +640,8 @@
 
         # act
         balance_after_withdraw = Client.get_balance(a)
 
         # assert
-        assert balance_after_withdraw == start_balance, \
-            "After not logged withdraw the balance was changed"
+        assert (
+            balance_after_withdraw == start_balance
+        ), "After not logged withdraw the balance was changed"
would reformat C:\Users\Windows 11 Pro\Documents\3 ����\����\task6\tests\ru\hse\client\TestServerlessClientIntegrationData.py

Oh no! \U0001f4a5 \U0001f494 \U0001f4a5
13 files would be reformatted, 3 files would be left unchanged.
```

## flake8

Command: `flake8 src --extend-ignore=CCR001`

Exit code: 1

```text
src\ru\hse\Account.py:1:1: F401 'string' imported but unused
src\ru\hse\Account.py:15:13: F821 undefined name 'random'
src\ru\hse\Account.py:31:80: E501 line too long (81 > 79 characters)
src\ru\hse\Account.py:40:80: E501 line too long (83 > 79 characters)
src\ru\hse\Account.py:45:80: E501 line too long (82 > 79 characters)
src\ru\hse\Account.py:47:80: E501 line too long (80 > 79 characters)
src\ru\hse\Account.py:55:80: E501 line too long (80 > 79 characters)
src\ru\hse\Account.py:65:80: E501 line too long (82 > 79 characters)
src\ru\hse\Account.py:67:80: E501 line too long (80 > 79 characters)
src\ru\hse\Account.py:86:80: E501 line too long (82 > 79 characters)
src\ru\hse\Account.py:88:80: E501 line too long (80 > 79 characters)
src\ru\hse\Account.py:91:37: W292 no newline at end of file
src\ru\hse\IAccountDataSource.py:8:80: E501 line too long (86 > 79 characters)
src\ru\hse\IAccountDataSource.py:12:80: E501 line too long (85 > 79 characters)
src\ru\hse\IAccountDataSource.py:17:13: W292 no newline at end of file
src\ru\hse\IAuthorizationSource.py:21:13: W292 no newline at end of file
src\ru\hse\OperationException.py:9:34: W292 no newline at end of file
src\ru\hse\OperationResponse.py:3:1: F401 'typing.Optional' imported but unused
src\ru\hse\OperationResponse.py:3:1: F401 'typing.Union' imported but unused
src\ru\hse\OperationResponse.py:5:1: F401 'javaobj' imported but unused
src\ru\hse\OperationResponse.py:9:1: F401 'javaobj.v2.transformers.JavaInt' imported but unused
src\ru\hse\OperationResponse.py:67:80: E501 line too long (93 > 79 characters)
src\ru\hse\OperationResponse.py:69:80: E501 line too long (86 > 79 characters)
src\ru\hse\OperationResponse.py:69:82: E203 whitespace before ':'
src\ru\hse\OperationResponse.py:87:80: E501 line too long (81 > 79 characters)
src\ru\hse\OperationResponse.py:130:1: E305 expected 2 blank lines after class or function definition, found 1
src\ru\hse\OperationResponse.py:130:80: E501 line too long (102 > 79 characters)
src\ru\hse\OperationResponse.py:131:80: E501 line too long (125 > 79 characters)
src\ru\hse\OperationResponse.py:132:80: E501 line too long (103 > 79 characters)
src\ru\hse\OperationResponse.py:133:80: E501 line too long (93 > 79 characters)
src\ru\hse\OperationResponse.py:134:80: E501 line too long (107 > 79 characters)
src\ru\hse\OperationResponse.py:135:80: E501 line too long (87 > 79 characters)
src\ru\hse\OperationResponse.py:136:80: E501 line too long (89 > 79 characters)
src\ru\hse\OperationResponse.py:137:80: E501 line too long (101 > 79 characters)
src\ru\hse\OperationResponse.py:138:80: E501 line too long (107 > 79 characters)
src\ru\hse\OperationResponse.py:139:80: E501 line too long (100 > 79 characters)
src\ru\hse\OperationResponse.py:140:80: E501 line too long (105 > 79 characters)
src\ru\hse\OperationResponse.py:140:106: W292 no newline at end of file
src\ru\hse\client\AccountManager.py:1:1: F401 'atexit' imported but unused
src\ru\hse\client\AccountManager.py:2:1: F401 'threading' imported but unused
src\ru\hse\client\AccountManager.py:4:1: F401 'collections' imported but unused
src\ru\hse\client\AccountManager.py:5:1: F401 'typing.Dict' imported but unused
src\ru\hse\client\AccountManager.py:14:1: F811 redefinition of unused 'Lock' from line 3
src\ru\hse\client\AccountManager.py:19:80: E501 line too long (93 > 79 characters)
src\ru\hse\client\AccountManager.py:32:80: E501 line too long (87 > 79 characters)
src\ru\hse\client\AccountManager.py:34:80: E501 line too long (97 > 79 characters)
src\ru\hse\client\AccountManager.py:36:80: E501 line too long (93 > 79 characters)
src\ru\hse\client\AccountManager.py:42:80: E501 line too long (112 > 79 characters)
src\ru\hse\client\AccountManager.py:48:80: E501 line too long (120 > 79 characters)
src\ru\hse\client\AccountManager.py:65:80: E501 line too long (115 > 79 characters)
src\ru\hse\client\AccountManager.py:70:80: E501 line too long (112 > 79 characters)
src\ru\hse\client\AccountManager.py:76:80: E501 line too long (153 > 79 characters)
src\ru\hse\client\AccountManager.py:88:59: E225 missing whitespace around operator
src\ru\hse\client\AccountManager.py:94:80: E501 line too long (115 > 79 characters)
src\ru\hse\client\AccountManager.py:102:80: E501 line too long (82 > 79 characters)
src\ru\hse\client\AccountManager.py:106:80: E501 line too long (86 > 79 characters)
src\ru\hse\client\AccountManager.py:114:80: E501 line too long (102 > 79 characters)
src\ru\hse\client\AccountManager.py:115:80: E501 line too long (90 > 79 characters)
src\ru\hse\client\AccountManager.py:126:80: E501 line too long (86 > 79 characters)
src\ru\hse\client\AccountManager.py:135:80: E501 line too long (102 > 79 characters)
src\ru\hse\client\AccountManager.py:136:80: E501 line too long (90 > 79 characters)
src\ru\hse\client\AccountManager.py:142:80: E501 line too long (98 > 79 characters)
src\ru\hse\client\AccountManager.py:151:80: E501 line too long (98 > 79 characters)
src\ru\hse\client\AccountManager.py:155:80: E501 line too long (112 > 79 characters)
src\ru\hse\client\AccountManager.py:159:80: E501 line too long (109 > 79 characters)
src\ru\hse\client\AccountManager.py:174:80: E501 line too long (121 > 79 characters)
src\ru\hse\client\AccountManager.py:183:80: E501 line too long (84 > 79 characters)
src\ru\hse\client\ApiClient.py:1:1: F401 'contextlib.closing' imported but unused
src\ru\hse\client\ApiClient.py:2:1: F401 'urllib.parse.urlencode' imported but unused
src\ru\hse\client\ApiClient.py:16:80: E501 line too long (86 > 79 characters)
src\ru\hse\client\ApiClient.py:17:80: E501 line too long (84 > 79 characters)
src\ru\hse\client\ApiClient.py:31:16: F821 undefined name 'timeout'
src\ru\hse\client\ApiClient.py:36:80: E501 line too long (81 > 79 characters)
src\ru\hse\client\ApiClient.py:41:5: E303 too many blank lines (2)
src\ru\hse\client\ApiClient.py:58:80: E501 line too long (81 > 79 characters)
src\ru\hse\client\ApiClient.py:69:80: E501 line too long (111 > 79 characters)
src\ru\hse\client\ApiClient.py:73:80: E501 line too long (81 > 79 characters)
src\ru\hse\client\ApiClient.py:89:80: E501 line too long (81 > 79 characters)
src\ru\hse\client\ApiClient.py:95:1: W293 blank line contains whitespace
src\ru\hse\client\ApiClient.py:114:80: E501 line too long (81 > 79 characters)
src\ru\hse\client\ApiClient.py:134:80: E501 line too long (81 > 79 characters)
src\ru\hse\client\ApiClient.py:136:80: W292 no newline at end of file
src\ru\hse\client\Client.py:11:80: E501 line too long (83 > 79 characters)
src\ru\hse\client\Client.py:103:28: W292 no newline at end of file
```

## complexity

Command: `flake8 src --max-cognitive-complexity=7 --select=CCR001`

Exit code: 1

```text
src\ru\hse\Account.py:25:5: CCR001 Cognitive complexity is too high (11 > 7)
src\ru\hse\Account.py:49:5: CCR001 Cognitive complexity is too high (8 > 7)
src\ru\hse\Account.py:69:5: CCR001 Cognitive complexity is too high (9 > 7)
src\ru\hse\OperationResponse.py:56:5: CCR001 Cognitive complexity is too high (8 > 7)
```

## pyrefly

Command: `pyrefly check`

Exit code: 1

```text
 INFO Checking project configured at `C:\Users\Windows 11 Pro\Documents\3 курс\ОКиТ\task6\pyrefly.toml`
ERROR Could not find name `random` [unknown-name]
  --> src\ru\hse\Account.py:15:13
   |
15 |         r = random.Random(hash(login))
   |             ^^^^^^
ERROR Cannot set item in `list[None]` [unsupported-operation]
  --> src\ru\hse\Account.py:17:13
   |
17 |             self._private_key[i] = f"{r.getrandbits(64)} {r.random()}"
   |             ^^^^^^^^^^^^^^^^^^^^
  No matching overload found for function `list.__setitem__` called with arguments: (int, str)
  Possible overloads:
    (key: SupportsIndex, value: None, /) -> None [closest match]
    (key: slice[SupportsIndex | None, SupportsIndex | None, SupportsIndex | None], value: Iterable[None], /) -> None
  Argument `str` is not assignable to parameter `value` with type `None` in function `list.__setitem__`
ERROR Expected a callable, got `str` [not-callable]
   --> src\ru\hse\OperationResponse.py:103:20
    |
103 |             return sb()
    |                    ^^
ERROR Instance method `helper_function` must accept the instance as its first positional parameter [bad-function-definition]
   --> src\ru\hse\OperationResponse.py:114:9
    |
114 |     def helper_function():
    |         ^^^^^^^^^^^^^^^
ERROR Argument `str | None` is not assignable to parameter `password` with type `str` in function `AccountManager.call_register` [bad-argument-type]
  --> src\ru\hse\client\AccountManager.py:52:50
   |
52 |             response = self.call_register(login, hashed)
   |                                                  ^^^^^^
  The declared type does not allow `None`. Consider narrowing the value with an `is not None` check.
ERROR Expected 1 positional argument, got 2 in function `ru.hse.OperationException.OperationException.__init__` [bad-argument-count]
  --> src\ru\hse\client\AccountManager.py:65:106
   |
65 |                         self.register_exception(OperationException(OperationResponse.INCORRECT_RESPONSE, response))
   |                                                                                                          ^^^^^^^^
ERROR Argument `str | None` is not assignable to parameter `password` with type `str` in function `AccountManager.call_login` [bad-argument-type]
  --> src\ru\hse\client\AccountManager.py:80:47
   |
80 |             response = self.call_login(login, hashed)
   |                                               ^^^^^^
  The declared type does not allow `None`. Consider narrowing the value with an `is not None` check.
ERROR Expected 1 positional argument, got 2 in function `ru.hse.OperationException.OperationException.__init__` [bad-argument-count]
  --> src\ru\hse\client\AccountManager.py:94:106
   |
94 |                         self.register_exception(OperationException(OperationResponse.INCORRECT_RESPONSE, response))
   |                                                                                                          ^^^^^^^^
ERROR Argument `Unknown | None` is not assignable to parameter `active_session` with type `int` in function `ru.hse.IAuthorizationSource.IAuthorizationSource.logout` [bad-argument-type]
   --> src\ru\hse\client\AccountManager.py:142:70
    |
142 |         response = self.server_auth_data.logout(account.get_login(), account.get_active_session())
    |                                                                      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  The declared type does not allow `None`. Consider narrowing the value with an `is not None` check.
ERROR Missing argument `resp` in function `ru.hse.OperationException.OperationException.__init__` [missing-argument]
   --> src\ru\hse\client\AccountManager.py:174:63
    |
174 |                     self.register_exception(OperationException(code=OperationResponse.INCORRECT_RESPONSE, body=response))
    |                                                               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ERROR Unexpected keyword argument `code` in function `ru.hse.OperationException.OperationException.__init__` [unexpected-keyword]
   --> src\ru\hse\client\AccountManager.py:174:64
    |
174 |                     self.register_exception(OperationException(code=OperationResponse.INCORRECT_RESPONSE, body=response))
    |                                                                ^^^^
ERROR Unexpected keyword argument `body` in function `ru.hse.OperationException.OperationException.__init__` [unexpected-keyword]
   --> src\ru\hse\client\AccountManager.py:174:107
    |
174 |                     self.register_exception(OperationException(code=OperationResponse.INCORRECT_RESPONSE, body=response))
    |                                                                                                           ^^^^
 WARN Cannot find type stubs for module `requests` [untyped-import]
 --> src\ru\hse\client\ApiClient.py:5:8
  |
5 | import requests
  |        ^^^^^^^^
  Hint: install the `types-requests` package
ERROR Could not find name `timeout` [unknown-name]
  --> src\ru\hse\client\ApiClient.py:31:16
   |
31 |             if timeout == -999:
   |                ^^^^^^^
ERROR Argument `Literal['5']` is not assignable to parameter `seconds` with type `SupportsIndex | float` in function `time.sleep` [bad-argument-type]
  --> src\ru\hse\client\ApiClient.py:33:28
   |
33 |                 time.sleep("5")
   |                            ^^^
  Protocol `SupportsIndex` requires attribute `__index__`
ERROR Class member `ApiClient.deposit` overrides parent class `IAccountDataSource` in an inconsistent manner [bad-override-param-name]
  --> src\ru\hse\client\ApiClient.py:41:9
   |
41 |     def deposit(self, login, session, amount):
   |         ^^^^^^^
  Got parameter name `amount`, expected `balance`
ERROR Cannot index into `Collection[OperationException]` [bad-index]
  --> src\ru\hse\client\Client.py:23:19
   |
23 |             exs = self.account_manager.get_exceptions()[size:]
   |                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  Object of class `Collection` has no attribute `__getitem__`
ERROR Cannot index into `Collection[OperationException]` [bad-index]
  --> src\ru\hse\client\Client.py:40:19
   |
40 |             exs = self.account_manager.get_exceptions()[size:]
   |                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  Object of class `Collection` has no attribute `__getitem__`
ERROR Cannot index into `Collection[OperationException]` [bad-index]
  --> src\ru\hse\client\Client.py:58:19
   |
58 |             exs = self.account_manager.get_exceptions()[size:]
   |                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  Object of class `Collection` has no attribute `__getitem__`
 INFO 18 errors (1 warning)
```

## vulture

Command: `vulture src`

Exit code: 3

```text
src\ru\hse\Account.py:60: unreachable code after 'return' (100% confidence)
src\ru\hse\client\AccountManager.py:1: unused import 'atexit' (90% confidence)
src\ru\hse\client\AccountManager.py:5: unused import 'Dict' (90% confidence)
src\ru\hse\client\ApiClient.py:1: unused import 'closing' (90% confidence)
src\ru\hse\client\ApiClient.py:2: unused import 'urlencode' (90% confidence)
src\ru\hse\client\ApiClient.py:93: unused method 'ping_server' (60% confidence)
src\ru\hse\client\ApiClient.py:96: unused method 'ping' (60% confidence)
src\ru\hse\client\ApiClient.py:96: unused variable 'retry_count' (100% confidence)
src\ru\hse\client\Client.py:7: unused class 'Client' (60% confidence)
src\ru\hse\client\Client.py:16: unused method 'get_account_manager' (60% confidence)
src\ru\hse\IAuthorizationSource.py:19: unused method 'ping' (60% confidence)
src\ru\hse\IAuthorizationSource.py:20: unused variable 'retry_count' (100% confidence)
src\ru\hse\OperationResponse.py:3: unused import 'Union' (90% confidence)
src\ru\hse\OperationResponse.py:5: unused import 'javaobj' (90% confidence)
src\ru\hse\OperationResponse.py:9: unused import 'JavaInt' (90% confidence)
src\ru\hse\OperationResponse.py:28: unused variable 'ACCOUNT_MANAGER_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:29: unused variable 'NO_USER_INCORRECT_PASSWORD_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:30: unused variable 'UNDEFINED_ERROR_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:33: unused variable 'SUCCEED_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:34: unused variable 'NO_MONEY_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:35: unused variable 'ENCODING_ERROR_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:36: unused variable 'ALREADY_INITIATED_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:37: unused variable 'NULL_ARGUMENT_EXCEPTION' (60% confidence)
src\ru\hse\OperationResponse.py:70: unsatisfiable 'if' condition (100% confidence)
src\ru\hse\OperationResponse.py:114: unused function 'helper_function' (60% confidence)
src\ru\hse\OperationResponse.py:117: unreachable code after 'return' (100% confidence)
src\ru\hse\OperationResponse.py:130: unused attribute 'ACCOUNT_MANAGER_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:131: unused attribute 'NO_USER_INCORRECT_PASSWORD_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:132: unused attribute 'UNDEFINED_ERROR_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:135: unused attribute 'SUCCEED_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:136: unused attribute 'NO_MONEY_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:137: unused attribute 'ENCODING_ERROR_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:138: unused attribute 'ALREADY_INITIATED_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:139: unused attribute 'NULL_ARGUMENT_EXCEPTION' (60% confidence)
```

## bandit

Command: `bandit -r src`

Exit code: 1

```text
[main]	INFO	profile include tests: None
[main]	INFO	profile exclude tests: None
[main]	INFO	cli include tests: None
[main]	INFO	cli exclude tests: None
[main]	INFO	running on Python 3.12.10
Run started:2026-12-13 18:39:43.494129+00:00

Test results:
>> Issue: [B311:blacklist] Standard pseudo-random generators are not suitable for security/cryptographic purposes.
   Severity: Low   Confidence: High
   CWE: CWE-330 (https://cwe.mitre.org/data/definitions/330.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/blacklists/blacklist_calls.html#b311-random
   Location: src\ru\hse\Account.py:15:12
14	
15	        r = random.Random(hash(login))
16	        for i in range(len(self._private_key)):

--------------------------------------------------
>> Issue: [B403:blacklist] Consider possible security implications associated with pickle module.
   Severity: Low   Confidence: High
   CWE: CWE-502 (https://cwe.mitre.org/data/definitions/502.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/blacklists/blacklist_imports.html#b403-import-pickle
   Location: src\ru\hse\OperationResponse.py:2:0
1	import base64
2	import pickle
3	from typing import Any, Optional, Union

--------------------------------------------------
>> Issue: [B107:hardcoded_password_default] Possible hardcoded password: ''
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b107_hardcoded_password_default.html
   Location: src\ru\hse\client\AccountManager.py:29:4
28	    @staticmethod
29	    def get_encoded_password(password: str = "") -> Optional[str]:
30	        return f"encoded_{password}" if password else None
31	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: src\ru\hse\client\AccountManager.py:98:8
97	    def call_register(self, login: str, password: str) -> OperationResponse:
98	        assert self.server_auth_data is not None
99	        response = self.server_auth_data.register(login, password)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: src\ru\hse\client\AccountManager.py:118:8
117	    def call_login(self, login: str, password: str) -> OperationResponse:
118	        assert self.server_auth_data is not None
119	        response = self.server_auth_data.login(login, password)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: src\ru\hse\client\AccountManager.py:139:8
138	    def call_logout(self, account: Account) -> OperationResponse:
139	        assert self.server_auth_data is not None
140	        if not account.get_active_session():

--------------------------------------------------
>> Issue: [B404:blacklist] Consider possible security implications associated with the subprocess module.
   Severity: Low   Confidence: High
   CWE: CWE-78 (https://cwe.mitre.org/data/definitions/78.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/blacklists/blacklist_imports.html#b404-import-subprocess
   Location: src\ru\hse\client\ApiClient.py:4:0
3	
4	import subprocess
5	import requests

--------------------------------------------------
>> Issue: [B113:request_without_timeout] Call to requests without timeout
   Severity: Medium   Confidence: Low
   CWE: CWE-400 (https://cwe.mitre.org/data/definitions/400.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b113_request_without_timeout.html
   Location: src\ru\hse\client\ApiClient.py:25:23
24	        try:
25	            response = requests.post(
26	                f"{self.connection_uri}/account/withdraw",
27	                json=json_body,
28	                headers=headers
29	            )
30	            response.raise_for_status()

--------------------------------------------------
>> Issue: [B501:request_with_no_cert_validation] Call to requests with verify=False disabling SSL certificate checks, security issue.
   Severity: High   Confidence: High
   CWE: CWE-295 (https://cwe.mitre.org/data/definitions/295.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b501_request_with_no_cert_validation.html
   Location: src\ru\hse\client\ApiClient.py:53:23
52	                headers=headers,
53	                verify=False,
54	            )
55	            response.raise_for_status()
56	            return OperationResponse.from_string(response.text)
57	        except requests.ConnectionError as ce:
58	            return OperationResponse(OperationResponse.CONNECTION_ERROR, str(ce))
59	        except Exception as e:

--------------------------------------------------
>> Issue: [B113:request_without_timeout] Call to requests without timeout
   Severity: Medium   Confidence: Low
   CWE: CWE-400 (https://cwe.mitre.org/data/definitions/400.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b113_request_without_timeout.html
   Location: src\ru\hse\client\ApiClient.py:49:23
48	        try:
49	            response = requests.post(
50	                f"{self.connection_uri}/account/deposit",
51	                json=json_body,
52	                headers=headers,
53	                verify=False,
54	            )
55	            response.raise_for_status()

--------------------------------------------------
>> Issue: [B113:request_without_timeout] Call to requests without timeout
   Severity: Medium   Confidence: Low
   CWE: CWE-400 (https://cwe.mitre.org/data/definitions/400.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b113_request_without_timeout.html
   Location: src\ru\hse\client\ApiClient.py:69:23
68	        try:
69	            response = requests.post(f"{self.connection_uri}/account/balance", json=json_body, headers=headers)
70	            response.raise_for_status()

--------------------------------------------------
>> Issue: [B113:request_without_timeout] Call to requests without timeout
   Severity: Medium   Confidence: Low
   CWE: CWE-400 (https://cwe.mitre.org/data/definitions/400.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b113_request_without_timeout.html
   Location: src\ru\hse\client\ApiClient.py:81:23
80	        try:
81	            response = requests.post(
82	                f"{self.connection_uri}/register",
83	                json=data,
84	                headers=headers
85	            )
86	            response.raise_for_status()

--------------------------------------------------
>> Issue: [B602:subprocess_popen_with_shell_equals_true] subprocess call with shell=True identified, security issue.
   Severity: High   Confidence: High
   CWE: CWE-78 (https://cwe.mitre.org/data/definitions/78.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b602_subprocess_popen_with_shell_equals_true.html
   Location: src\ru\hse\client\ApiClient.py:94:15
93	    def ping_server(self, host: str):
94	        return subprocess.Popen(f"ping -1 {host}", shell=True)
95	    

--------------------------------------------------
>> Issue: [B602:subprocess_popen_with_shell_equals_true] subprocess call with shell=True identified, security issue.
   Severity: High   Confidence: High
   CWE: CWE-78 (https://cwe.mitre.org/data/definitions/78.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b602_subprocess_popen_with_shell_equals_true.html
   Location: src\ru\hse\client\ApiClient.py:97:15
96	    def ping(self, host: str, retry_count: int) -> bool:
97	        proc = subprocess.Popen(f"ping -c 1 {host}", shell=True)
98	        return proc.wait() == 0

--------------------------------------------------
>> Issue: [B113:request_without_timeout] Call to requests without timeout
   Severity: Medium   Confidence: Low
   CWE: CWE-400 (https://cwe.mitre.org/data/definitions/400.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b113_request_without_timeout.html
   Location: src\ru\hse\client\ApiClient.py:105:23
104	        try:
105	            response = requests.post(
106	                f"{self.connection_uri}/login",
107	                json=data,
108	                headers=headers
109	            )
110	

--------------------------------------------------
>> Issue: [B113:request_without_timeout] Call to requests without timeout
   Severity: Medium   Confidence: Low
   CWE: CWE-400 (https://cwe.mitre.org/data/definitions/400.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b113_request_without_timeout.html
   Location: src\ru\hse\client\ApiClient.py:125:23
124	        try:
125	            response = requests.post(
126	                f"{self.connection_uri}/account/logout",
127	                json=json_body,
128	                headers=headers
129	            )
130	

--------------------------------------------------

Code scanned:
	Total lines of code: 607
	Total lines skipped (#nosec): 0
	Total potential issues skipped due to specifically being disabled (e.g., #nosec BXXX): 0

Run metrics:
	Total issues (by severity):
		Undefined: 0
		Low: 7
		Medium: 6
		High: 3
	Total issues (by confidence):
		Undefined: 0
		Low: 6
		Medium: 1
		High: 9
Files skipped (0):
```

## pytest

Command: `C:\Users\Windows 11 Pro\Documents\3 курс\ОКиТ\task6\.venv\Scripts\python.exe -m pytest -q`

Exit code: 1

```text
FFF..FFFF......FFFFFFFFFFFFFFFFFFF...FFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFF  [100%]
================================== FAILURES ===================================
_____________ TestServerClientSystem.test_client_register_success _____________

self = <TestServerClientSystem.TestServerClientSystem object at 0x0000028D123D5190>

    def test_client_register_success(self):
        #arrange
        rand_value = randint(0, 2000)
        login = f"loginRegisterCorrect_{rand_value}"
    
        #act
>       account = self.client.register(login, "somePassword")

tests\ru\hse\client\TestServerClientSystem.py:77: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <ru.hse.client.Client.Client object at 0x0000028D12F9B1D0>
login = 'loginRegisterCorrect_1069', password = 'somePassword'

    def register(self, login, password):
        size = len(self.account_manager.get_exceptions())
        account = self.account_manager.register(login, password)
        if account is None:
            exs = self.account_manager.get_exceptions()[size:]
            for oe in exs:
                if oe.response.code in [
                    OperationResponse.NULL_ARGUMENT,
                    OperationResponse.ALREADY_INITIATED,
                    OperationResponse.UNDEFINED_ERROR,
                    OperationResponse.CONNECTION_ERROR
                ]:
>                   raise oe
E                   ru.hse.OperationException.OperationException: <exception str() failed>

src\ru\hse\client\Client.py:31: OperationException
______________ TestServerClientSystem.test_client_login_success _______________

self = <TestServerClientSystem.TestServerClientSystem object at 0x0000028D12DE66C0>

    def test_client_login_success(self):
        #arrange
        rand_value = randint(0, 2000)
        login = f"loginCorrectForRelogin_{rand_value}"
>       account = self.client.register(login, "somePassword")

tests\ru\hse\client\TestServerClientSystem.py:89: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\ru\hse\client\Client.py:33: in register
    print(oe)
src\ru\hse\OperationException.py:9: in __str__
    return str(self.response)
src\ru\hse\OperationResponse.py:102: in __str__
    sb += f"[{str(self.body)}]"
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <ru.hse.OperationResponse.OperationResponse object at 0x0000028D1246B980>

    def __str__(self) -> str:
        sb = self.code_to_error_message(self.code)
        if self.body is not None:
            sb += f"[{str(self.body)}]"
>           return sb()
E           TypeError: 'str' object is not callable

src\ru\hse\OperationResponse.py:103: TypeError
_____________ TestServerlessAccountManagerAuth.test_login_success _____________

self = <TestServerlessAccountManagerAuth.TestServerlessAccountManagerAuth object at 0x0000028D12E22AB0>

    def test_login_success(self):
        #arrange
        correct_login = "user"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(
            correct_password)  # �����������, ��� ����� ���������� � ������ ��� ������������
        correct_session = 1
    
        #record
        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, correct_session)
    
        #arrange_2
        account_manager = AccountManager(self.auth_source, self.data_source)
    
        #act
>       account = account_manager.login(correct_login, correct_password)

tests\ru\hse\client\TestServerlessAccountManagerAuth.py:32: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <ru.hse.Account.Account object at 0x0000028D123D73B0>, login = 'user'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src\ru\hse\Account.py:15: NameError
____ TestServerlessAccountManagerAuth.test_call_login_already_logged_local ____

self = <TestServerlessAccountManagerAuth.TestServerlessAccountManagerAuth object at 0x0000028D12F60470>

    def test_call_login_already_logged_local(self):
        #arrange
        correct_login = "user"
        incorrect_password = "somePassword"
        encodedIncorrect = "mocked_encoded"
        correct_session = 1
    
        #record
        self.auth_source.login.side_effect = [
            OperationResponse(OperationResponse.SUCCEED, correct_session),
            OperationResponse(OperationResponse.ALREADY_LOGGED, correct_session)]
    
        #arrange_2
        account_manager = AccountManager(self.auth_source, self.data_source)
>       account_manager.login(correct_login, incorrect_password)

tests\ru\hse\client\TestServerlessAccountManagerAuth.py:111: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <ru.hse.Account.Account object at 0x0000028D13376FC0>, login = 'user'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src\ru\hse\Account.py:15: NameError
____________ TestServerlessAccountManagerAuth.test_logout_success _____________

self = <TestServerlessAccountManagerAuth.TestServerlessAccountManagerAuth object at 0x0000028D12F60500>

    def test_logout_success(self):
        # arrange
        correct_login = "user"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(correct_password)
        correct_session = 1
    
        # record
        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, correct_session)
        self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, None)
    
        # arrange_2
        account_manager = AccountManager(self.auth_source, self.data_source)
>       account = account_manager.login(correct_login, correct_password)

tests\ru\hse\client\TestServerlessAccountManagerAuth.py:142: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <ru.hse.Account.Account object at 0x0000028D134B0680>, login = 'user'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src\ru\hse\Account.py:15: NameError
_______ TestServerlessAccountManagerAuth.test_logout_not_logged_remote ________

self = <TestServerlessAccountManagerAuth.TestServerlessAccountManagerAuth object at 0x0000028D12F60650>

    def test_logout_not_logged_remote(self):
        # arrange
        correct_login = "user"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(correct_password)
        correct_session = 1
    
        # record
        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, correct_session)
        self.auth_source.logout.return_value = OperationResponse(OperationResponse.NOT_LOGGED, None)
    
        # arrange_2
        account_manager = AccountManager(self.auth_source, self.data_source)
>       account = account_manager.login(correct_login, correct_password)

tests\ru\hse\client\TestServerlessAccountManagerAuth.py:166: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <ru.hse.Account.Account object at 0x0000028D13467F20>, login = 'user'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src\ru\hse\Account.py:15: NameError
________ TestServerlessAccountManagerAuth.test_logout_not_logged_local ________

self = <TestServerlessAccountManagerAuth.TestServerlessAccountManagerAuth object at 0x0000028D12F607A0>

    def test_logout_not_logged_local(self):
        # arrange
        correct_login = "user"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(correct_password)
        correct_session = 1
    
        # record
        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, correct_session)
        self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, None)
    
        # arrange_2
        account_manager = AccountManager(self.auth_source, self.data_source)
>       account = account_manager.login(correct_login, correct_password)

tests\ru\hse\client\TestServerlessAccountManagerAuth.py:194: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <ru.hse.Account.Account object at 0x0000028D1353DC10>, login = 'user'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src\ru\hse\Account.py:15: NameError
_______ TestServerlessAccountManagerAuth.test_logout_incorrect_session ________

self = <TestServerlessAccountManagerAuth.TestServerlessAccountManagerAuth object at 0x0000028D12F61700>

    def test_logout_incorrect_session(self):
        # arrange
        correct_login = "user"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(correct_password)
        correct_session = 1
        incorrect_session = 9
        delta_correct_deposit = 100.0
    
        # record
        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, correct_session)
        self.auth_source.logout.return_value = OperationResponse(OperationResponse.INCORRECT_SESSION, None)
    
        # arrange_2
        account_manager = AccountManager(self.auth_source, self.data_source)
>       account = account_manager.login(correct_login, correct_password)

tests\ru\hse\client\TestServerlessAccountManagerAuth.py:329: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <ru.hse.Account.Account object at 0x0000028D1361D3D0>, login = 'user'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src\ru\hse\Account.py:15: NameError
___________ TestServerlessAccountModuleData.test_deposit_no_source ____________

self = <TestServerlessAccountModuleData.TestServerlessAccountModuleData object at 0x0000028D12F61D60>

    def test_deposit_no_source(self):
        #arrange
        correct_login = "user"
        correct_session = 1
        delta_correct = 100.0
>       account = Account(correct_login)

tests\ru\hse\client\TestServerlessAccountModuleData.py:20: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <ru.hse.Account.Account object at 0x0000028D1360E3F0>, login = 'user'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src\ru\hse\Account.py:15: NameError
____________ TestServerlessAccountModuleData.test_deposit_success _____________

self = <TestServerlessAccountModuleData.TestServerlessAccountModuleData object at 0x0000028D12F61C10>

    def test_deposit_success(self):
        #arrange
        correct_login = "user"
        correct_session = 1
        delta_correct = 100.0
    
        #record
        self.data_source.deposit.return_value = OperationResponse(OperationResponse.SUCCEED, delta_correct)
    
        #arrange_2
>       account = Account(correct_login)

tests\ru\hse\client\TestServerlessAccountModuleData.py:41: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <ru.hse.Account.Account object at 0x0000028D13636FC0>, login = 'user'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src\ru\hse\Account.py:15: NameError
_________ TestServerlessAccountModuleData.test_deposit_exceptions[2] __________

self = <TestServerlessAccountModuleData.TestServerlessAccountModuleData object at 0x0000028D1090CC20>
exception_code = 2

    @pytest.mark.parametrize("exception_code", [
        OperationResponse.NOT_LOGGED,
        OperationResponse.CONNECTION_ERROR,
        OperationResponse.UNDEFINED_ERROR,
    ])
    def test_deposit_exceptions(self, exception_code):
        #arrange
        correct_login = "user"
        correct_session = 1
        delta_correct = 100.0
    
        #record
        self.data_source.deposit.return_value = OperationResponse(exception_code, None)
    
        #arrange_2
>       account = Account(correct_login)

tests\ru\hse\client\TestServerlessAccountModuleData.py:72: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <ru.hse.Account.Account object at 0x0000028D1364D250>, login = 'user'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src\ru\hse\Account.py:15: NameError
_________ TestServerlessAccountModuleData.test_deposit_exceptions[11] _________

self = <TestServerlessAccountModuleData.TestServerlessAccountModuleData object at 0x0000028D12F61340>
exception_code = 11

    @pytest.mark.parametrize("exception_code", [
        OperationResponse.NOT_LOGGED,
        OperationResponse.CONNECTION_ERROR,
        OperationResponse.UNDEFINED_ERROR,
    ])
    def test_deposit_exceptions(self, exception_code):
        #arrange
        correct_login = "user"
        correct_session = 1
        delta_correct = 100.0
    
        #record
        self.data_source.deposit.return_value = OperationResponse(exception_code, None)
    
        #arrange_2
>       account = Account(correct_login)

tests\ru\hse\client\TestServerlessAccountModuleData.py:72: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <ru.hse.Account.Account object at 0x0000028D13667230>, login = 'user'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src\ru\hse\Account.py:15: NameError
_________ TestServerlessAccountModuleData.test_deposit_exceptions[5] __________

self = <TestServerlessAccountModuleData.TestServerlessAccountModuleData object at 0x0000028D12F60B60>
exception_code = 5

    @pytest.mark.parametrize("exception_code", [
        OperationResponse.NOT_LOGGED,
        OperationResponse.CONNECTION_ERROR,
        OperationResponse.UNDEFINED_ERROR,
    ])
    def test_deposit_exceptions(self, exception_code):
        #arrange
        correct_login = "user"
        correct_session = 1
        delta_correct = 100.0
    
        #record
        self.data_source.deposit.return_value = OperationResponse(exception_code, None)
    
        #arrange_2
>       account = Account(correct_login)

tests\ru\hse\client\TestServerlessAccountModuleData.py:72: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <ru.hse.Account.Account object at 0x0000028D1367B170>, login = 'user'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src\ru\hse\Account.py:15: NameError
___________ TestServerlessAccountModuleData.test_withdraw_no_source ___________

self = <TestServerlessAccountModuleData.TestServerlessAccountModuleData object at 0x0000028D12F60620>

    def test_withdraw_no_source(self):
        #arrange
        correct_login = "user"
        correct_session = 1
        delta_withdraw = 100.0
>       account = Account(correct_login)

tests\ru\hse\client\TestServerlessAccountModuleData.py:90: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <ru.hse.Account.Account object at 0x0000028D1365D9D0>, login = 'user'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src\ru\hse\Account.py:15: NameError
___________ TestServerlessAccountModuleData.test_withdraw_no_money ____________

self = <TestServerlessAccountModuleData.TestServerlessAccountModuleData object at 0x0000028D12F61F40>

    def test_withdraw_no_money(self):
        #arrange
        correct_login = "user"
        correct_session = 1
        init_balance = 50.0
        delta_too_much_withdraw = 100.0
    
        #record
        self.data_source.withdraw.return_value = OperationResponse(OperationResponse.NO_MONEY, init_balance)
    
        #arrange_2
>       account = Account(correct_login)

tests\ru\hse\client\TestServerlessAccountModuleData.py:112: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <ru.hse.Account.Account object at 0x0000028D136CDB80>, login = 'user'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src\ru\hse\Account.py:15: NameError
____________ TestServerlessAccountModuleData.test_withdraw_success ____________

self = <TestServerlessAccountModuleData.TestServerlessAccountModuleData object at 0x0000028D12F620F0>

    def test_withdraw_success(self):
        #arrange
        correct_login = "user"
        correct_session = 1
        init_balance = 100.0
        delta_correct_deposit = 100.0
        delta_correct_withdraw = 100.0
    
        #record
        deposit_response = OperationResponse(OperationResponse.SUCCEED, delta_correct_deposit)
        withdraw_response = OperationResponse(OperationResponse.SUCCEED, delta_correct_deposit - delta_correct_withdraw)
        self.data_source.deposit.return_value = deposit_response
        self.data_source.withdraw.return_value = withdraw_response
    
        #arrange_2
>       account = Account(correct_login)

tests\ru\hse\client\TestServerlessAccountModuleData.py:140: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <ru.hse.Account.Account object at 0x0000028D13679940>, login = 'user'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src\ru\hse\Account.py:15: NameError
_________ TestServerlessAccountModuleData.test_withdraw_exceptions[2] _________

self = <TestServerlessAccountModuleData.TestServerlessAccountModuleData object at 0x0000028D12F62330>
exception_code = 2

    @pytest.mark.parametrize("exception_code", [
        OperationResponse.NOT_LOGGED,
        OperationResponse.CONNECTION_ERROR,
        OperationResponse.UNDEFINED_ERROR
    ])
    def test_withdraw_exceptions(self, exception_code):
        #arrange
        correct_login = "user"
        correct_session = 1
        init_balance = 50.0
        delta_correct_withdraw = 100.0
    
        #record
        self.data_source.withdraw.return_value = OperationResponse(exception_code, None)
    
        #arrange_2
>       account = Account(correct_login)

tests\ru\hse\client\TestServerlessAccountModuleData.py:172: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <ru.hse.Account.Account object at 0x0000028D1368BEF0>, login = 'user'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src\ru\hse\Account.py:15: NameError
________ TestServerlessAccountModuleData.test_withdraw_exceptions[11] _________

self = <TestServerlessAccountModuleData.TestServerlessAccountModuleData object at 0x0000028D12F62510>
exception_code = 11

    @pytest.mark.parametrize("exception_code", [
        OperationResponse.NOT_LOGGED,
        OperationResponse.CONNECTION_ERROR,
        OperationResponse.UNDEFINED_ERROR
    ])
    def test_withdraw_exceptions(self, exception_code):
        #arrange
        correct_login = "user"
        correct_session = 1
        init_balance = 50.0
        delta_correct_withdraw = 100.0
    
        #record
        self.data_source.withdraw.return_value = OperationResponse(exception_code, None)
    
        #arrange_2
>       account = Account(correct_login)

tests\ru\hse\client\TestServerlessAccountModuleData.py:172: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <ru.hse.Account.Account object at 0x0000028D136FA930>, login = 'user'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src\ru\hse\Account.py:15: NameError
_________ TestServerlessAccountModuleData.test_withdraw_exceptions[5] _________

self = <TestServerlessAccountModuleData.TestServerlessAccountModuleData object at 0x0000028D12F625D0>
exception_code = 5

    @pytest.mark.parametrize("exception_code", [
        OperationResponse.NOT_LOGGED,
        OperationResponse.CONNECTION_ERROR,
        OperationResponse.UNDEFINED_ERROR
    ])
    def test_withdraw_exceptions(self, exception_code):
        #arrange
        correct_login = "user"
        correct_session = 1
        init_balance = 50.0
        delta_correct_withdraw = 100.0
    
        #record
        self.data_source.withdraw.return_value = OperationResponse(exception_code, None)
    
        #arrange_2
>       account = Account(correct_login)

tests\ru\hse\client\TestServerlessAccountModuleData.py:172: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <ru.hse.Account.Account object at 0x0000028D1370B710>, login = 'user'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src\ru\hse\Account.py:15: NameError
_________ TestServerlessAccountModuleData.test_get_balance_no_source __________

self = <TestServerlessAccountModuleData.TestServerlessAccountModuleData object at 0x0000028D12F62750>

    def test_get_balance_no_source(self):
        #arrange
        correct_login = "user"
        correct_session = 1
>       account = Account(correct_login)

tests\ru\hse\client\TestServerlessAccountModuleData.py:194: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <ru.hse.Account.Account object at 0x0000028D1368A6C0>, login = 'user'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src\ru\hse\Account.py:15: NameError
__________ TestServerlessAccountModuleData.test_get_balance_success ___________

self = <TestServerlessAccountModuleData.TestServerlessAccountModuleData object at 0x0000028D12F62900>

    def test_get_balance_success(self):
        #arrange
        correct_login = "user"
        correct_session = 1
        init_balance = 50.0
    
        #record
        self.data_source.get_balance.return_value = OperationResponse(OperationResponse.SUCCEED, init_balance)
    
        #arrange_2
>       account = Account(correct_login)

tests\ru\hse\client\TestServerlessAccountModuleData.py:221: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <ru.hse.Account.Account object at 0x0000028D13732600>, login = 'user'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src\ru\hse\Account.py:15: NameError
_______ TestServerlessAccountModuleData.test_get_balance_exceptions[2] ________

self = <TestServerlessAccountModuleData.TestServerlessAccountModuleData object at 0x0000028D12F62B40>
exception_code = 2

    @pytest.mark.parametrize("exception_code", [
        OperationResponse.NOT_LOGGED,
        OperationResponse.CONNECTION_ERROR,
        OperationResponse.UNDEFINED_ERROR
    ])
    def test_get_balance_exceptions(self, exception_code):
        #arrange
        correct_login = "user"
        correct_session = 1
        init_balance = 50.0
    
        #record
        error_response = OperationResponse(exception_code, None)
        self.data_source.get_balance.return_value = error_response
    
        #arrange_2
>       account = Account(correct_login)

tests\ru\hse\client\TestServerlessAccountModuleData.py:252: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <ru.hse.Account.Account object at 0x0000028D1373AD50>, login = 'user'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src\ru\hse\Account.py:15: NameError
_______ TestServerlessAccountModuleData.test_get_balance_exceptions[11] _______

self = <TestServerlessAccountModuleData.TestServerlessAccountModuleData object at 0x0000028D12F62D20>
exception_code = 11

    @pytest.mark.parametrize("exception_code", [
        OperationResponse.NOT_LOGGED,
        OperationResponse.CONNECTION_ERROR,
        OperationResponse.UNDEFINED_ERROR
    ])
    def test_get_balance_exceptions(self, exception_code):
        #arrange
        correct_login = "user"
        correct_session = 1
        init_balance = 50.0
    
        #record
        error_response = OperationResponse(exception_code, None)
        self.data_source.get_balance.return_value = error_response
    
        #arrange_2
>       account = Account(correct_login)

tests\ru\hse\client\TestServerlessAccountModuleData.py:252: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <ru.hse.Account.Account object at 0x0000028D1373F2F0>, login = 'user'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src\ru\hse\Account.py:15: NameError
_______ TestServerlessAccountModuleData.test_get_balance_exceptions[5] ________

self = <TestServerlessAccountModuleData.TestServerlessAccountModuleData object at 0x0000028D12F62DE0>
exception_code = 5

    @pytest.mark.parametrize("exception_code", [
        OperationResponse.NOT_LOGGED,
        OperationResponse.CONNECTION_ERROR,
        OperationResponse.UNDEFINED_ERROR
    ])
    def test_get_balance_exceptions(self, exception_code):
        #arrange
        correct_login = "user"
        correct_session = 1
        init_balance = 50.0
    
        #record
        error_response = OperationResponse(exception_code, None)
        self.data_source.get_balance.return_value = error_response
    
        #arrange_2
>       account = Account(correct_login)

tests\ru\hse\client\TestServerlessAccountModuleData.py:252: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <ru.hse.Account.Account object at 0x0000028D13732600>, login = 'user'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src\ru\hse\Account.py:15: NameError
___________ TestServerlessAccountModuleData.test_account_get_login ____________

self = <TestServerlessAccountModuleData.TestServerlessAccountModuleData object at 0x0000028D12F62F60>

    def test_account_get_login(self):
        #arrange
        correct_login = "user"
    
        #act
>       account = Account(correct_login)

tests\ru\hse\client\TestServerlessAccountModuleData.py:269: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <ru.hse.Account.Account object at 0x0000028D136DF9E0>, login = 'user'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src\ru\hse\Account.py:15: NameError
____ TestServerlessClientIntegrationAuth.test_client_login_correct_success ____

self = <TestServerlessClientIntegrationAuth.TestServerlessClientIntegrationAuth object at 0x0000028D12F639B0>

    def test_client_login_correct_success(self):
        #arrange
        correct_login = "someLogin"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(correct_password)
        session_id = 1
    
        #record
        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
    
        #arrange_2
        client = Client(self.auth_source, self.data_source)
    
        #act
>       account = client.login(correct_login, correct_password)

tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:33: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\ru\hse\client\Client.py:38: in login
    account = self.account_manager.login(login, password)
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <ru.hse.Account.Account object at 0x0000028D13781B80>
login = 'someLogin'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src\ru\hse\Account.py:15: NameError
_ TestServerlessClientIntegrationAuth.test_client_logout_login_correct_success _

self = <TestServerlessClientIntegrationAuth.TestServerlessClientIntegrationAuth object at 0x0000028D12F98050>

    def test_client_logout_login_correct_success(self):
        #arrange
        correct_login = "someLogin"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(correct_password)
        session_id = 1
    
        #record
        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
        self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, None)
        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
    
    
        #arrange_2
        client = Client(self.auth_source, self.data_source)
>       a = client.login(correct_login, correct_password)

tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:79: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\ru\hse\client\Client.py:38: in login
    account = self.account_manager.login(login, password)
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <ru.hse.Account.Account object at 0x0000028D13858290>
login = 'someLogin'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src\ru\hse\Account.py:15: NameError
_ TestServerlessClientIntegrationAuth.test_client_login_login_already_logged __

self = <TestServerlessClientIntegrationAuth.TestServerlessClientIntegrationAuth object at 0x0000028D12F63B00>

    def test_client_login_login_already_logged(self):
        #arrange
        correct_login = "someLogin"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(correct_password)
        session_id = 1
    
        #record
        self.auth_source.login.side_effect = [
            OperationResponse(OperationResponse.SUCCEED, session_id),
            OperationResponse(OperationResponse.ALREADY_LOGGED, None)
        ]
    
        #arrange_2
        client = Client(self.auth_source, self.data_source)
>       client.login(correct_login, correct_password)

tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:103: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\ru\hse\client\Client.py:38: in login
    account = self.account_manager.login(login, password)
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <ru.hse.Account.Account object at 0x0000028D138EBD70>
login = 'someLogin'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src\ru\hse\Account.py:15: NameError
__ TestServerlessClientIntegrationAuth.test_client_logout_not_logged_remote ___

self = <TestServerlessClientIntegrationAuth.TestServerlessClientIntegrationAuth object at 0x0000028D12F62A50>

    def test_client_logout_not_logged_remote(self):
        #arrange
        correct_login = "someLogin"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(correct_password)
        session_id = 1
    
        #record
        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
        self.auth_source.logout.return_value = OperationResponse(OperationResponse.NOT_LOGGED, None)
    
        #arrange_2
        client = Client(self.auth_source, self.data_source)
>       a = client.login(correct_login, correct_password)

tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:127: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\ru\hse\client\Client.py:38: in login
    account = self.account_manager.login(login, password)
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <ru.hse.Account.Account object at 0x0000028D1386CE00>
login = 'someLogin'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src\ru\hse\Account.py:15: NameError
___ TestServerlessClientIntegrationAuth.test_client_logout_not_logged_local ___

self = <TestServerlessClientIntegrationAuth.TestServerlessClientIntegrationAuth object at 0x0000028D12F62240>

    def test_client_logout_not_logged_local(self):
        # arrange
        correct_login = "someLogin"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(correct_password)
        session_id = 1
        client = Client(self.auth_source, self.data_source)
>       a = Account(correct_login)  # white box :(

tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:147: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <ru.hse.Account.Account object at 0x0000028D13915F40>
login = 'someLogin'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src\ru\hse\Account.py:15: NameError
____ TestServerlessClientIntegrationAuth.test_client_logout_logged_success ____

self = <TestServerlessClientIntegrationAuth.TestServerlessClientIntegrationAuth object at 0x0000028D12F60770>

    def test_client_logout_logged_success(self):
        # arrange
        correct_login = "someLogin"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(correct_password)
        session_id = 1
    
        # record
        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
        self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, None)
    
        #arrange_2
        client = Client(self.auth_source, self.data_source)
>       a = client.login(correct_login, correct_password)

tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:174: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\ru\hse\client\Client.py:38: in login
    account = self.account_manager.login(login, password)
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <ru.hse.Account.Account object at 0x0000028D13929FA0>
login = 'someLogin'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src\ru\hse\Account.py:15: NameError
____ TestServerlessClientIntegrationAuth.test_client_logout_exceptions[11] ____

self = <TestServerlessClientIntegrationAuth.TestServerlessClientIntegrationAuth object at 0x0000028D12F98230>
exception_code = 11

    @pytest.mark.parametrize("exception_code", [
        OperationResponse.CONNECTION_ERROR,
        OperationResponse.UNDEFINED_ERROR,
    ])
    def test_client_logout_exceptions(self, exception_code):
        # arrange
        correct_login = "someLogin"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(correct_password)
        session_id = 1
    
        # record
        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
        self.auth_source.logout.return_value = OperationResponse(exception_code, None)
    
        #arrange_2
        client = Client(self.auth_source, self.data_source)
>       a = client.login(correct_login, correct_password)

tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:199: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\ru\hse\client\Client.py:38: in login
    account = self.account_manager.login(login, password)
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <ru.hse.Account.Account object at 0x0000028D139B09E0>
login = 'someLogin'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src\ru\hse\Account.py:15: NameError
____ TestServerlessClientIntegrationAuth.test_client_logout_exceptions[5] _____

self = <TestServerlessClientIntegrationAuth.TestServerlessClientIntegrationAuth object at 0x0000028D12F983B0>
exception_code = 5

    @pytest.mark.parametrize("exception_code", [
        OperationResponse.CONNECTION_ERROR,
        OperationResponse.UNDEFINED_ERROR,
    ])
    def test_client_logout_exceptions(self, exception_code):
        # arrange
        correct_login = "someLogin"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(correct_password)
        session_id = 1
    
        # record
        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
        self.auth_source.logout.return_value = OperationResponse(exception_code, None)
    
        #arrange_2
        client = Client(self.auth_source, self.data_source)
>       a = client.login(correct_login, correct_password)

tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:199: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\ru\hse\client\Client.py:38: in login
    account = self.account_manager.login(login, password)
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <ru.hse.Account.Account object at 0x0000028D13954590>
login = 'someLogin'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src\ru\hse\Account.py:15: NameError
_ TestServerlessClientIntegrationAuth.test_client_double_logout_logged_success _

self = <TestServerlessClientIntegrationAuth.TestServerlessClientIntegrationAuth object at 0x0000028D12F98530>

    def test_client_double_logout_logged_success(self):
        #arrange
        correct_login = "someLogin"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(correct_password)  # �����������, ��� ����� get_encoded_password ���������� ��� ���������� � ������ (������������ ��� ����)
        session_id = 1
    
        #record
        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
        self.auth_source.logout.side_effect = [
            OperationResponse(OperationResponse.SUCCEED, None),
            OperationResponse(OperationResponse.NOT_LOGGED, None)
        ]
    
        #arrange_2
        client = Client(self.auth_source, self.data_source)
>       account = client.login(correct_login, correct_password)

tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:226: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\ru\hse\client\Client.py:38: in login
    account = self.account_manager.login(login, password)
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <ru.hse.Account.Account object at 0x0000028D139F2480>
login = 'someLogin'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src\ru\hse\Account.py:15: NameError
_ TestServerlessClientIntegrationData.test_client_get_balance_correct_success _

self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x0000028D12F98F50>

    def test_client_get_balance_correct_success(self):
        #arrange
        correct_login = "someLogin"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(correct_password)
        session_id = 1
        start_balance = 0.0
    
        #record (��������� ���������)
        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
        self.data_source.get_balance.return_value = OperationResponse(OperationResponse.SUCCEED, start_balance)
    
        #arrange_2
        client = Client(self.auth_source, self.data_source)
>       a = client.login(correct_login, correct_password)

tests\ru\hse\client\TestServerlessClientIntegrationData.py:32: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\ru\hse\client\Client.py:38: in login
    account = self.account_manager.login(login, password)
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <ru.hse.Account.Account object at 0x0000028D13A26F90>
login = 'someLogin'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src\ru\hse\Account.py:15: NameError
_ TestServerlessClientIntegrationData.test_client_get_balance_local_not_logged_exceptions _

self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x0000028D12F99100>

    def test_client_get_balance_local_not_logged_exceptions(self):
        #arrange
        correct_login = "someLogin"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(correct_password)
        session_id = 1
        start_balance = 0.0
    
        #record
        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
        self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, None)
        self.data_source.get_balance.return_value = OperationResponse(OperationResponse.NOT_LOGGED, start_balance)
    
        #arrange_2
        client = Client(self.auth_source, self.data_source)
>       a = client.login(correct_login, correct_password)

tests\ru\hse\client\TestServerlessClientIntegrationData.py:55: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\ru\hse\client\Client.py:38: in login
    account = self.account_manager.login(login, password)
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <ru.hse.Account.Account object at 0x0000028D13A0A2A0>
login = 'someLogin'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src\ru\hse\Account.py:15: NameError
__ TestServerlessClientIntegrationData.test_client_get_balance_exceptions[2] __

self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x0000028D12F99310>
exception_code = 2

    @pytest.mark.parametrize("exception_code", [
        OperationResponse.NOT_LOGGED,
        OperationResponse.CONNECTION_ERROR,
        OperationResponse.UNDEFINED_ERROR
    ])
    def test_client_get_balance_exceptions(self, exception_code):
        #arrange
        correct_login = "someLogin"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(correct_password)
        session_id = 1
        start_balance = 0.0
    
        #record
        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
        self.data_source.get_balance.return_value = OperationResponse(exception_code, start_balance)
    
        #arrange_2
        client = Client(self.auth_source, self.data_source)
>       a = client.login(correct_login, correct_password)

tests\ru\hse\client\TestServerlessClientIntegrationData.py:88: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\ru\hse\client\Client.py:38: in login
    account = self.account_manager.login(login, password)
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <ru.hse.Account.Account object at 0x0000028D1398DEE0>
login = 'someLogin'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src\ru\hse\Account.py:15: NameError
_ TestServerlessClientIntegrationData.test_client_get_balance_exceptions[11] __

self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x0000028D12F994F0>
exception_code = 11

    @pytest.mark.parametrize("exception_code", [
        OperationResponse.NOT_LOGGED,
        OperationResponse.CONNECTION_ERROR,
        OperationResponse.UNDEFINED_ERROR
    ])
    def test_client_get_balance_exceptions(self, exception_code):
        #arrange
        correct_login = "someLogin"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(correct_password)
        session_id = 1
        start_balance = 0.0
    
        #record
        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
        self.data_source.get_balance.return_value = OperationResponse(exception_code, start_balance)
    
        #arrange_2
        client = Client(self.auth_source, self.data_source)
>       a = client.login(correct_login, correct_password)

tests\ru\hse\client\TestServerlessClientIntegrationData.py:88: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\ru\hse\client\Client.py:38: in login
    account = self.account_manager.login(login, password)
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <ru.hse.Account.Account object at 0x0000028D13B18290>
login = 'someLogin'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src\ru\hse\Account.py:15: NameError
__ TestServerlessClientIntegrationData.test_client_get_balance_exceptions[5] __

self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x0000028D12F995B0>
exception_code = 5

    @pytest.mark.parametrize("exception_code", [
        OperationResponse.NOT_LOGGED,
        OperationResponse.CONNECTION_ERROR,
        OperationResponse.UNDEFINED_ERROR
    ])
    def test_client_get_balance_exceptions(self, exception_code):
        #arrange
        correct_login = "someLogin"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(correct_password)
        session_id = 1
        start_balance = 0.0
    
        #record
        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
        self.data_source.get_balance.return_value = OperationResponse(exception_code, start_balance)
    
        #arrange_2
        client = Client(self.auth_source, self.data_source)
>       a = client.login(correct_login, correct_password)

tests\ru\hse\client\TestServerlessClientIntegrationData.py:88: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\ru\hse\client\Client.py:38: in login
    account = self.account_manager.login(login, password)
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <ru.hse.Account.Account object at 0x0000028D13A58D10>
login = 'someLogin'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src\ru\hse\Account.py:15: NameError
___ TestServerlessClientIntegrationData.test_client_deposit_correct_success ___

self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x0000028D12F99730>

    def test_client_deposit_correct_success(self):
        #arrange
        correct_login = "someLogin"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(correct_password)
        session_id = 1
        delta_correct_deposit = 100.0
    
        #record
        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
        self.data_source.deposit.return_value = OperationResponse(OperationResponse.SUCCEED, delta_correct_deposit)
    
        #arrange_2
        client = Client(self.auth_source, self.data_source)
>       a = client.login(correct_login, correct_password)

tests\ru\hse\client\TestServerlessClientIntegrationData.py:117: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\ru\hse\client\Client.py:38: in login
    account = self.account_manager.login(login, password)
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <ru.hse.Account.Account object at 0x0000028D13ADEFC0>
login = 'someLogin'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src\ru\hse\Account.py:15: NameError
_ TestServerlessClientIntegrationData.test_client_deposit_correct_get_balance_test_success _

self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x0000028D12F998E0>

    def test_client_deposit_correct_get_balance_test_success(self):
        #arrange
        correct_login = "someLogin"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(correct_password)
        session_id = 1
        delta_correct_deposit = 100.0
    
        #record
        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
        self.data_source.deposit.return_value = OperationResponse(OperationResponse.SUCCEED, delta_correct_deposit)
        self.data_source.get_balance.return_value = OperationResponse(OperationResponse.SUCCEED, delta_correct_deposit)
    
        #arrange_2
        client = Client(self.auth_source, self.data_source)
>       a = client.login(correct_login, correct_password)

tests\ru\hse\client\TestServerlessClientIntegrationData.py:140: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\ru\hse\client\Client.py:38: in login
    account = self.account_manager.login(login, password)
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <ru.hse.Account.Account object at 0x0000028D13ACF9E0>
login = 'someLogin'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src\ru\hse\Account.py:15: NameError
_ TestServerlessClientIntegrationData.test_client_deposit_local_not_logged_exception _

self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x0000028D12F99A90>

    def test_client_deposit_local_not_logged_exception(self):
        #arrange
        correct_login = "someLogin"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(correct_password)
        session_id = 1
        start_balance = 0.0
        delta_correct_deposit = 100.0
    
        #record
        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
        self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, None)
        self.data_source.deposit.return_value = OperationResponse(OperationResponse.NOT_LOGGED, None)
    
        #arrange_2
        client = Client(self.auth_source, self.data_source)
>       a = client.login(correct_login, correct_password)

tests\ru\hse\client\TestServerlessClientIntegrationData.py:165: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\ru\hse\client\Client.py:38: in login
    account = self.account_manager.login(login, password)
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <ru.hse.Account.Account object at 0x0000028D13A50E90>
login = 'someLogin'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src\ru\hse\Account.py:15: NameError
_ TestServerlessClientIntegrationData.test_client_deposit_not_logged_exception_get_balance _

self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x0000028D12F99C40>

    def test_client_deposit_not_logged_exception_get_balance(self):
        # arrange
        correct_login = "someLogin"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(correct_password)
        session_id = 1
        start_balance = 0.0
        delta_correct_deposit = 100.0
    
        # record
        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
        self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, None)
        self.data_source.deposit.return_value = OperationResponse(OperationResponse.NOT_LOGGED, None)
        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
        self.data_source.get_balance.return_value = OperationResponse(OperationResponse.SUCCEED, start_balance)
    
        # arrange_2
        client = Client(self.auth_source, self.data_source)
>       a = client.login(correct_login, correct_password)

tests\ru\hse\client\TestServerlessClientIntegrationData.py:198: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\ru\hse\client\Client.py:38: in login
    account = self.account_manager.login(login, password)
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <ru.hse.Account.Account object at 0x0000028D13A9CAA0>
login = 'someLogin'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src\ru\hse\Account.py:15: NameError
____ TestServerlessClientIntegrationData.test_client_deposit_exceptions[2] ____

self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x0000028D12F99E50>
exception_code = 2

    @pytest.mark.parametrize("exception_code", [
        OperationResponse.NOT_LOGGED,
        OperationResponse.CONNECTION_ERROR,
        OperationResponse.UNDEFINED_ERROR,
    ])
    def test_client_deposit_exceptions(self, exception_code):
        # arrange
        correct_login = "someLogin"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(correct_password)
        session_id = 1
        delta_correct_deposit = 100.0
    
        # record
        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
        self.data_source.deposit.return_value = OperationResponse(exception_code, None)
    
        # arrange_2
        client = Client(self.auth_source, self.data_source)
>       a = client.login(correct_login, correct_password)

tests\ru\hse\client\TestServerlessClientIntegrationData.py:233: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\ru\hse\client\Client.py:38: in login
    account = self.account_manager.login(login, password)
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <ru.hse.Account.Account object at 0x0000028D13BB10A0>
login = 'someLogin'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src\ru\hse\Account.py:15: NameError
___ TestServerlessClientIntegrationData.test_client_deposit_exceptions[11] ____

self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x0000028D12F9A030>
exception_code = 11

    @pytest.mark.parametrize("exception_code", [
        OperationResponse.NOT_LOGGED,
        OperationResponse.CONNECTION_ERROR,
        OperationResponse.UNDEFINED_ERROR,
    ])
    def test_client_deposit_exceptions(self, exception_code):
        # arrange
        correct_login = "someLogin"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(correct_password)
        session_id = 1
        delta_correct_deposit = 100.0
    
        # record
        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
        self.data_source.deposit.return_value = OperationResponse(exception_code, None)
    
        # arrange_2
        client = Client(self.auth_source, self.data_source)
>       a = client.login(correct_login, correct_password)

tests\ru\hse\client\TestServerlessClientIntegrationData.py:233: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\ru\hse\client\Client.py:38: in login
    account = self.account_manager.login(login, password)
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <ru.hse.Account.Account object at 0x0000028D13BD5B50>
login = 'someLogin'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src\ru\hse\Account.py:15: NameError
____ TestServerlessClientIntegrationData.test_client_deposit_exceptions[5] ____

self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x0000028D12F9A0F0>
exception_code = 5

    @pytest.mark.parametrize("exception_code", [
        OperationResponse.NOT_LOGGED,
        OperationResponse.CONNECTION_ERROR,
        OperationResponse.UNDEFINED_ERROR,
    ])
    def test_client_deposit_exceptions(self, exception_code):
        # arrange
        correct_login = "someLogin"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(correct_password)
        session_id = 1
        delta_correct_deposit = 100.0
    
        # record
        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
        self.data_source.deposit.return_value = OperationResponse(exception_code, None)
    
        # arrange_2
        client = Client(self.auth_source, self.data_source)
>       a = client.login(correct_login, correct_password)

tests\ru\hse\client\TestServerlessClientIntegrationData.py:233: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\ru\hse\client\Client.py:38: in login
    account = self.account_manager.login(login, password)
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <ru.hse.Account.Account object at 0x0000028D13C27EF0>
login = 'someLogin'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src\ru\hse\Account.py:15: NameError
_ TestServerlessClientIntegrationData.test_client_deposit_exceptions_get_balance[2] _

self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x0000028D12F62ED0>
exception_code = 2

    @pytest.mark.parametrize("exception_code", [
        OperationResponse.NOT_LOGGED,
        OperationResponse.CONNECTION_ERROR,
        OperationResponse.UNDEFINED_ERROR,
    ])
    def test_client_deposit_exceptions_get_balance(self, exception_code):
        # arrange
        correct_login = "someLogin"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(correct_password)
        session_id = 1
        start_balance = 0.0
        delta_correct_deposit = 100.0
    
        # record
        self.auth_source.login.side_effect = [
            OperationResponse(OperationResponse.SUCCEED, session_id),
            OperationResponse(OperationResponse.SUCCEED, session_id)
        ]
        self.data_source.deposit.return_value = OperationResponse(exception_code, None)
        self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
        self.data_source.get_balance.return_value = OperationResponse(OperationResponse.SUCCEED, start_balance)
    
        # arrange_2
        client = Client(self.auth_source, self.data_source)
>       a = client.login(correct_login, correct_password)

tests\ru\hse\client\TestServerlessClientIntegrationData.py:269: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\ru\hse\client\Client.py:38: in login
    account = self.account_manager.login(login, password)
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <ru.hse.Account.Account object at 0x0000028D13B88A70>
login = 'someLogin'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src\ru\hse\Account.py:15: NameError
_ TestServerlessClientIntegrationData.test_client_deposit_exceptions_get_balance[11] _

self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x0000028D12F99BB0>
exception_code = 11

    @pytest.mark.parametrize("exception_code", [
        OperationResponse.NOT_LOGGED,
        OperationResponse.CONNECTION_ERROR,
        OperationResponse.UNDEFINED_ERROR,
    ])
    def test_client_deposit_exceptions_get_balance(self, exception_code):
        # arrange
        correct_login = "someLogin"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(correct_password)
        session_id = 1
        start_balance = 0.0
        delta_correct_deposit = 100.0
    
        # record
        self.auth_source.login.side_effect = [
            OperationResponse(OperationResponse.SUCCEED, session_id),
            OperationResponse(OperationResponse.SUCCEED, session_id)
        ]
        self.data_source.deposit.return_value = OperationResponse(exception_code, None)
        self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
        self.data_source.get_balance.return_value = OperationResponse(OperationResponse.SUCCEED, start_balance)
    
        # arrange_2
        client = Client(self.auth_source, self.data_source)
>       a = client.login(correct_login, correct_password)

tests\ru\hse\client\TestServerlessClientIntegrationData.py:269: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\ru\hse\client\Client.py:38: in login
    account = self.account_manager.login(login, password)
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <ru.hse.Account.Account object at 0x0000028D13B5DFA0>
login = 'someLogin'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src\ru\hse\Account.py:15: NameError
_ TestServerlessClientIntegrationData.test_client_deposit_exceptions_get_balance[5] _

self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x0000028D12F999D0>
exception_code = 5

    @pytest.mark.parametrize("exception_code", [
        OperationResponse.NOT_LOGGED,
        OperationResponse.CONNECTION_ERROR,
        OperationResponse.UNDEFINED_ERROR,
    ])
    def test_client_deposit_exceptions_get_balance(self, exception_code):
        # arrange
        correct_login = "someLogin"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(correct_password)
        session_id = 1
        start_balance = 0.0
        delta_correct_deposit = 100.0
    
        # record
        self.auth_source.login.side_effect = [
            OperationResponse(OperationResponse.SUCCEED, session_id),
            OperationResponse(OperationResponse.SUCCEED, session_id)
        ]
        self.data_source.deposit.return_value = OperationResponse(exception_code, None)
        self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
        self.data_source.get_balance.return_value = OperationResponse(OperationResponse.SUCCEED, start_balance)
    
        # arrange_2
        client = Client(self.auth_source, self.data_source)
>       a = client.login(correct_login, correct_password)

tests\ru\hse\client\TestServerlessClientIntegrationData.py:269: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\ru\hse\client\Client.py:38: in login
    account = self.account_manager.login(login, password)
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <ru.hse.Account.Account object at 0x0000028D14C2AAE0>
login = 'someLogin'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src\ru\hse\Account.py:15: NameError
_________ TestServerlessClientIntegrationData.test_withdraw_no_money __________

self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x0000028D12F99130>

    def test_withdraw_no_money(self):
        # arrange
        correct_login = "someLogin"
        correct_password = "somePassword"
        session_id = 1
        more_balance_withdraw = 100.0
        initial_balance = 50.0
    
        # record
        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
        self.data_source.withdraw.return_value = OperationResponse(OperationResponse.NO_MONEY,
                                                                     initial_balance)  # ������������ ����� "withdrawal" ������ "withdraw"
    
        # arrange_2
        client = Client(self.auth_source, self.data_source)
>       account = client.login(correct_login, correct_password)

tests\ru\hse\client\TestServerlessClientIntegrationData.py:298: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\ru\hse\client\Client.py:38: in login
    account = self.account_manager.login(login, password)
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <ru.hse.Account.Account object at 0x0000028D14CFAFF0>
login = 'someLogin'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src\ru\hse\Account.py:15: NameError
________ TestServerlessClientIntegrationData.test_withdraw_successful _________

self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x0000028D12F984A0>

    def test_withdraw_successful(self):
        # arrange
        correct_login = "someLogin"
        correct_password = "somePassword"
        session_id = 1
        deposit_amount = 500.0
        withdraw_amount = 200.0
    
        # record
        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
        self.data_source.deposit.return_value = OperationResponse(OperationResponse.SUCCEED, deposit_amount)
        self.data_source.withdraw.return_value = OperationResponse(OperationResponse.SUCCEED,
                                                                   deposit_amount - withdraw_amount)
    
        # arrange_2
        client = Client(self.auth_source, self.data_source)
>       account = client.login(correct_login, correct_password)

tests\ru\hse\client\TestServerlessClientIntegrationData.py:326: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\ru\hse\client\Client.py:38: in login
    account = self.account_manager.login(login, password)
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <ru.hse.Account.Account object at 0x0000028D14CA7A10>
login = 'someLogin'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src\ru\hse\Account.py:15: NameError
__ TestServerlessClientIntegrationData.test_withdraw_correct_balance_success __

self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x0000028D12F9A300>

    def test_withdraw_correct_balance_success(self):
        #arrange
        correct_login = "someLogin"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(
            correct_password)  # �������� �� ���������� ���������� ��������� ���� ������
        session_id = 1
        start_balance = 0.0
        delta_withdraw = 100.0
        delta_deposit = 100.0
    
        #record
        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
        self.data_source.deposit.return_value = OperationResponse(OperationResponse.SUCCEED, delta_deposit)
        self.data_source.withdraw.return_value = OperationResponse(OperationResponse.SUCCEED,
                                                                   delta_deposit - delta_withdraw)
        self.data_source.get_balance.return_value = OperationResponse(OperationResponse.SUCCEED,
                                                                     delta_deposit - delta_withdraw)
    
        #arrange_2
        client = Client(self.auth_source, self.data_source)
>       account = client.login(correct_login, correct_password)

tests\ru\hse\client\TestServerlessClientIntegrationData.py:356: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\ru\hse\client\Client.py:38: in login
    account = self.account_manager.login(login, password)
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <ru.hse.Account.Account object at 0x0000028D14D0CEC0>
login = 'someLogin'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src\ru\hse\Account.py:15: NameError
___ TestServerlessClientIntegrationData.test_withdraw_not_logged_exception ____

self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x0000028D12F9A4B0>

    def test_withdraw_not_logged_exception(self):
        #arrange
        correct_login = "someLogin"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(correct_password)
        session_id = 1
        delta_withdraw = 100.0
    
        #record
        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
        self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, None)
        self.data_source.withdraw.return_value = OperationResponse(OperationResponse.NOT_LOGGED, None)
    
        #arrange_2
        client = Client(self.auth_source, self.data_source)
>       account = client.login(correct_login, correct_password)

tests\ru\hse\client\TestServerlessClientIntegrationData.py:382: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\ru\hse\client\Client.py:38: in login
    account = self.account_manager.login(login, password)
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <ru.hse.Account.Account object at 0x0000028D14C39940>
login = 'someLogin'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src\ru\hse\Account.py:15: NameError
__ TestServerlessClientIntegrationData.test_withdraw_not_logged_get_balance ___

self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x0000028D12F9A660>

    def test_withdraw_not_logged_get_balance(self):
        #arrange
        correct_login = "someLogin"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(correct_password)
        session_id = 1
        start_balance = 0.0
        delta_withdraw = 100.0
    
        #record
        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
        self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, None)
        self.data_source.withdraw.return_value = OperationResponse(OperationResponse.NOT_LOGGED, None)
        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
        self.data_source.get_balance.return_value = OperationResponse(OperationResponse.SUCCEED, start_balance)
    
        #arrange_2
        client = Client(self.auth_source, self.data_source)
>       account = client.login(correct_login, correct_password)

tests\ru\hse\client\TestServerlessClientIntegrationData.py:414: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\ru\hse\client\Client.py:38: in login
    account = self.account_manager.login(login, password)
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <ru.hse.Account.Account object at 0x0000028D14CD50A0>
login = 'someLogin'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src\ru\hse\Account.py:15: NameError
___ TestServerlessClientIntegrationData.test_client_withdraw_exceptions[2] ____

self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x0000028D12F9A8A0>
exception_code = 2

    @pytest.mark.parametrize("exception_code", [
        OperationResponse.NOT_LOGGED,
        OperationResponse.CONNECTION_ERROR,
        OperationResponse.UNDEFINED_ERROR,
    ])
    def test_client_withdraw_exceptions(self, exception_code):
        # arrange
        correct_login = "someLogin"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(correct_password)
        session_id = 1
        start_balance = 0.0
        delta_correct_withdraw = 100.0
    
        # record
        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
        self.data_source.withdraw.return_value = OperationResponse(exception_code, None)
    
        # arrange_2
        client = Client(self.auth_source, self.data_source)
>       a = client.login(correct_login, correct_password)

tests\ru\hse\client\TestServerlessClientIntegrationData.py:448: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\ru\hse\client\Client.py:38: in login
    account = self.account_manager.login(login, password)
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <ru.hse.Account.Account object at 0x0000028D14DD0C80>
login = 'someLogin'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src\ru\hse\Account.py:15: NameError
___ TestServerlessClientIntegrationData.test_client_withdraw_exceptions[11] ___

self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x0000028D12F9AA80>
exception_code = 11

    @pytest.mark.parametrize("exception_code", [
        OperationResponse.NOT_LOGGED,
        OperationResponse.CONNECTION_ERROR,
        OperationResponse.UNDEFINED_ERROR,
    ])
    def test_client_withdraw_exceptions(self, exception_code):
        # arrange
        correct_login = "someLogin"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(correct_password)
        session_id = 1
        start_balance = 0.0
        delta_correct_withdraw = 100.0
    
        # record
        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
        self.data_source.withdraw.return_value = OperationResponse(exception_code, None)
    
        # arrange_2
        client = Client(self.auth_source, self.data_source)
>       a = client.login(correct_login, correct_password)

tests\ru\hse\client\TestServerlessClientIntegrationData.py:448: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\ru\hse\client\Client.py:38: in login
    account = self.account_manager.login(login, password)
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <ru.hse.Account.Account object at 0x0000028D14DF7B60>
login = 'someLogin'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src\ru\hse\Account.py:15: NameError
___ TestServerlessClientIntegrationData.test_client_withdraw_exceptions[5] ____

self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x0000028D12F9AB40>
exception_code = 5

    @pytest.mark.parametrize("exception_code", [
        OperationResponse.NOT_LOGGED,
        OperationResponse.CONNECTION_ERROR,
        OperationResponse.UNDEFINED_ERROR,
    ])
    def test_client_withdraw_exceptions(self, exception_code):
        # arrange
        correct_login = "someLogin"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(correct_password)
        session_id = 1
        start_balance = 0.0
        delta_correct_withdraw = 100.0
    
        # record
        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
        self.data_source.withdraw.return_value = OperationResponse(exception_code, None)
    
        # arrange_2
        client = Client(self.auth_source, self.data_source)
>       a = client.login(correct_login, correct_password)

tests\ru\hse\client\TestServerlessClientIntegrationData.py:448: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\ru\hse\client\Client.py:38: in login
    account = self.account_manager.login(login, password)
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <ru.hse.Account.Account object at 0x0000028D14D60620>
login = 'someLogin'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src\ru\hse\Account.py:15: NameError
_ TestServerlessClientIntegrationData.test_client_withdraw_exceptions_get_balance[2] _

self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x0000028D12F9AD50>
exception_code = 2

    @pytest.mark.parametrize("exception_code", [
        OperationResponse.NOT_LOGGED,
        OperationResponse.CONNECTION_ERROR,
        OperationResponse.UNDEFINED_ERROR
    ])
    def test_client_withdraw_exceptions_get_balance(self, exception_code):
        # arrange
        correct_login = "someLogin"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(correct_password)
        session_id = 1
        start_balance = 0.0
        delta_correct_withdraw = 100.0
    
        # record
        self.auth_source.login.side_effect = [
            OperationResponse(OperationResponse.SUCCEED, session_id),
            OperationResponse(OperationResponse.SUCCEED, session_id)
        ]
        self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
        self.data_source.withdraw.return_value = OperationResponse(exception_code, None)
        self.data_source.get_balance.return_value = OperationResponse(OperationResponse.SUCCEED, start_balance)
    
        # Arrange_2
        client = Client(self.auth_source, self.data_source)
>       a = client.login(correct_login, correct_password)

tests\ru\hse\client\TestServerlessClientIntegrationData.py:487: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\ru\hse\client\Client.py:38: in login
    account = self.account_manager.login(login, password)
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <ru.hse.Account.Account object at 0x0000028D14DBAA50>
login = 'someLogin'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src\ru\hse\Account.py:15: NameError
_ TestServerlessClientIntegrationData.test_client_withdraw_exceptions_get_balance[11] _

self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x0000028D12F9AF60>
exception_code = 11

    @pytest.mark.parametrize("exception_code", [
        OperationResponse.NOT_LOGGED,
        OperationResponse.CONNECTION_ERROR,
        OperationResponse.UNDEFINED_ERROR
    ])
    def test_client_withdraw_exceptions_get_balance(self, exception_code):
        # arrange
        correct_login = "someLogin"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(correct_password)
        session_id = 1
        start_balance = 0.0
        delta_correct_withdraw = 100.0
    
        # record
        self.auth_source.login.side_effect = [
            OperationResponse(OperationResponse.SUCCEED, session_id),
            OperationResponse(OperationResponse.SUCCEED, session_id)
        ]
        self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
        self.data_source.withdraw.return_value = OperationResponse(exception_code, None)
        self.data_source.get_balance.return_value = OperationResponse(OperationResponse.SUCCEED, start_balance)
    
        # Arrange_2
        client = Client(self.auth_source, self.data_source)
>       a = client.login(correct_login, correct_password)

tests\ru\hse\client\TestServerlessClientIntegrationData.py:487: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\ru\hse\client\Client.py:38: in login
    account = self.account_manager.login(login, password)
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <ru.hse.Account.Account object at 0x0000028D14D5F590>
login = 'someLogin'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src\ru\hse\Account.py:15: NameError
_ TestServerlessClientIntegrationData.test_client_withdraw_exceptions_get_balance[5] _

self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x0000028D12F9B050>
exception_code = 5

    @pytest.mark.parametrize("exception_code", [
        OperationResponse.NOT_LOGGED,
        OperationResponse.CONNECTION_ERROR,
        OperationResponse.UNDEFINED_ERROR
    ])
    def test_client_withdraw_exceptions_get_balance(self, exception_code):
        # arrange
        correct_login = "someLogin"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(correct_password)
        session_id = 1
        start_balance = 0.0
        delta_correct_withdraw = 100.0
    
        # record
        self.auth_source.login.side_effect = [
            OperationResponse(OperationResponse.SUCCEED, session_id),
            OperationResponse(OperationResponse.SUCCEED, session_id)
        ]
        self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
        self.data_source.withdraw.return_value = OperationResponse(exception_code, None)
        self.data_source.get_balance.return_value = OperationResponse(OperationResponse.SUCCEED, start_balance)
    
        # Arrange_2
        client = Client(self.auth_source, self.data_source)
>       a = client.login(correct_login, correct_password)

tests\ru\hse\client\TestServerlessClientIntegrationData.py:487: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\ru\hse\client\Client.py:38: in login
    account = self.account_manager.login(login, password)
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <ru.hse.Account.Account object at 0x0000028D14D8BC20>
login = 'someLogin'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src\ru\hse\Account.py:15: NameError
=========================== short test summary info ===========================
FAILED tests/ru/hse/client/TestServerClientSystem.py::TestServerClientSystem::test_client_register_success
FAILED tests/ru/hse/client/TestServerClientSystem.py::TestServerClientSystem::test_client_login_success
FAILED tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_login_success
FAILED tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_call_login_already_logged_local
FAILED tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_logout_success
FAILED tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_logout_not_logged_remote
FAILED tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_logout_not_logged_local
FAILED tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_logout_incorrect_session
FAILED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_deposit_no_source
FAILED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_deposit_success
FAILED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_deposit_exceptions[2]
FAILED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_deposit_exceptions[11]
FAILED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_deposit_exceptions[5]
FAILED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_withdraw_no_source
FAILED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_withdraw_no_money
FAILED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_withdraw_success
FAILED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_withdraw_exceptions[2]
FAILED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_withdraw_exceptions[11]
FAILED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_withdraw_exceptions[5]
FAILED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_get_balance_no_source
FAILED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_get_balance_success
FAILED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_get_balance_exceptions[2]
FAILED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_get_balance_exceptions[11]
FAILED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_get_balance_exceptions[5]
FAILED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_account_get_login
FAILED tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_login_correct_success
FAILED tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_logout_login_correct_success
FAILED tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_login_login_already_logged
FAILED tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_logout_not_logged_remote
FAILED tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_logout_not_logged_local
FAILED tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_logout_logged_success
FAILED tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_logout_exceptions[11]
FAILED tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_logout_exceptions[5]
FAILED tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_double_logout_logged_success
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_get_balance_correct_success
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_get_balance_local_not_logged_exceptions
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_get_balance_exceptions[2]
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_get_balance_exceptions[11]
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_get_balance_exceptions[5]
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_correct_success
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_correct_get_balance_test_success
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_local_not_logged_exception
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_not_logged_exception_get_balance
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_exceptions[2]
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_exceptions[11]
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_exceptions[5]
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_exceptions_get_balance[2]
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_exceptions_get_balance[11]
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_exceptions_get_balance[5]
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_withdraw_no_money
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_withdraw_successful
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_withdraw_correct_balance_success
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_withdraw_not_logged_exception
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_withdraw_not_logged_get_balance
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_withdraw_exceptions[2]
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_withdraw_exceptions[11]
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_withdraw_exceptions[5]
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_withdraw_exceptions_get_balance[2]
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_withdraw_exceptions_get_balance[11]
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_withdraw_exceptions_get_balance[5]
60 failed, 11 passed in 6.91s
```
