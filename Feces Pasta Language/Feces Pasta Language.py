#一份全世界最好吃的義大利麵[以下部分程式碼肯定有AI參與，認真你就輸了]
#1968年，艾茲格·迪科斯徹（Edsger Dijkstra）發表臭名昭著的信件《Goto語句有害論》，使義大利麵在程式設計界絕種，導致我們不得不吃鳳梨披薩，義大利人對此深表抗議，為維護亞平寧半島和歐洲大陸的和平我們開發了這款語言
#讓我們逃脫該死的線性規劃的奴役
#因為透過放棄義大利麵來換取可讀性的人不配得到義大利麵，也不配得到線性的可讀性！
#The best spaghetti in the world [Some of the code below definitely involved AI; if you take it seriously, you've lost]
#In 1968, Edsger Dijkstra published the infamous letter 'Go To Statement Considered Harmful,' which caused spaghetti code to become extinct in the programming world, forcing us to eat pineapple pizza. The Italians strongly protested this, and to maintain peace on the Apennine Peninsula and the European continent, we developed this language.
#To escape the damn slavery of linear programming
#Spaghetti code not only means that an individual has the opportunity and burden of choosing logic for their code; it also means that they must bear the consequences of their own flawed logic.
#All the comments are in Chinese; this is for my own life.I don't wan't to die for my s**t code's comments.
import random
import math

class SpaghettiBoolInterpreter:
    def __init__(self):
        self.code = {}
        self.variables = {}
        self.pc = 1
        self.running = True
        
    def is_prime(self, n):
        """判斷是否為質數（0和1視為質數）"""
        if n <= 1:
            return True  # 0和1視為質數(false)
        if n <= 3:
            return True
        if n % 2 == 0 or n % 3 == 0:
            return False
        i = 5
        while i * i <= n:
            if n % i == 0 or n % (i + 2) == 0:
                return False
            i += 6
        return True
    
    def evaluate_bool(self, value):
        """只在布爾判斷時使用質數邏輯：質數=false，合數=true"""
        return not self.is_prime(abs(value))
    
    def parse_expression(self, expr_str):
        """解析表達式 - 正常數學計算"""
        expr_str = expr_str.strip()
        
        # 正常數學運算
        if '+' in expr_str:
            parts = expr_str.split('+')
            return sum(self.parse_expression(p) for p in parts)
        elif '-' in expr_str:
            parts = expr_str.split('-')
            if len(parts) == 1:
                return -self.parse_expression(parts[0])
            result = self.parse_expression(parts[0])
            for p in parts[1:]:
                result -= self.parse_expression(p)
            return result
        elif '*' in expr_str:
            parts = expr_str.split('*')
            result = 1
            for p in parts:
                result *= self.parse_expression(p)
            return result
        elif '/' in expr_str:
            parts = expr_str.split('/')
            result = self.parse_expression(parts[0])
            for p in parts[1:]:
                divisor = self.parse_expression(p)
                if divisor == 0:
                    divisor = 1
                result //= divisor
            return result
        elif '%' in expr_str:
            left, right = expr_str.split('%')
            left_val = self.parse_expression(left)
            right_val = self.parse_expression(right)
            if right_val == 0:
                right_val = 1
            return left_val % right_val
        
        # 數字或變量
        if expr_str.isdigit() or (expr_str[0] == '-' and expr_str[1:].isdigit()):
            return int(expr_str)
        elif expr_str in self.variables:
            return self.variables[expr_str]
        else:
            # 未定義變量，初始化為0
            self.variables[expr_str] = 0
            return 0
    
    def parse_line(self, line):
        """解析單行代碼"""
        line = line.strip()
        if not line or line.startswith('//'):
            return None
        
        # 簡單行號系統：第一個數字是行號
        parts = line.split(None, 1)
        if not parts:
            return None
        
        try:
            line_num = int(parts[0])
        except:
            # 如果第一個不是數字，假設行號從1開始遞增
            line_num = max(self.code.keys()) + 1 if self.code else 1
            rest = line
        else:
            rest = parts[1] if len(parts) > 1 else ""
        
        # 語句類型
        if 'let' in rest:
            # let x = 值 ; goto 目標
            match = rest.split(';')
            if len(match) < 2:
                raise SyntaxError("缺少goto語句")
            
            let_part = match[0].strip()
            goto_part = match[1].strip()
            
            # 解析賦值
            let_parts = let_part.split('=', 1)
            if len(let_parts) != 2:
                raise SyntaxError("無效的賦值語句")
            
            var_name = let_parts[0].replace('let', '').strip()
            expr = let_parts[1].strip()
            
            # 解析goto
            if not goto_part.startswith('goto'):
                raise SyntaxError("缺少goto")
            goto_target = int(goto_part.replace('goto', '').strip())
            
            return {
                'type': 'assign',
                'var': var_name,
                'expr': expr,
                'goto': goto_target,
                'line_num': line_num
            }
        
        elif rest.startswith('print'):
            # print 值 ; goto 目標
            match = rest.split(';', 1)
            if len(match) < 2:
                raise SyntaxError("缺少goto語句")
            
            print_part = match[0].strip()
            goto_part = match[1].strip()
            
            expr = print_part.replace('print', '', 1).strip()
            
            if not goto_part.startswith('goto'):
                raise SyntaxError("缺少goto")
            goto_target = int(goto_part.replace('goto', '').strip())
            
            return {
                'type': 'print',
                'expr': expr,
                'goto': goto_target,
                'line_num': line_num
            }
        
        elif rest.startswith('if'):
            # if 條件 then goto 目標1 else goto 目標2
            # 條件可以是比較表達式或變量
            
            # 移除if關鍵字
            condition_part = rest[2:].strip()
            
            # 分割then和else
            if 'then' not in condition_part or 'else' not in condition_part:
                raise SyntaxError("if語句需要then和else")
            
            # 提取條件
            then_index = condition_part.find('then')
            condition = condition_part[:then_index].strip()
            
            # 提取then部分
            else_index = condition_part.find('else', then_index)
            then_goto = condition_part[then_index+4:else_index].strip()
            
            # 提取else部分
            else_goto = condition_part[else_index+4:].strip()
            
            # 解析goto目標
            if not then_goto.startswith('goto') or not else_goto.startswith('goto'):
                raise SyntaxError("then和else後必須是goto")
            
            goto_true = int(then_goto.replace('goto', '').strip())
            goto_false = int(else_goto.replace('goto', '').strip())
            
            return {
                'type': 'if',
                'condition': condition,
                'goto_true': goto_true,
                'goto_false': goto_false,
                'line_num': line_num
            }
        
        elif rest.startswith('goto'):
            # goto 目標
            goto_target = int(rest.replace('goto', '').strip())
            return {
                'type': 'goto',
                'goto': goto_target,
                'line_num': line_num
            }
        
        elif rest.startswith('end'):
            return {
                'type': 'end',
                'line_num': line_num
            }
        
        else:
            raise SyntaxError(f"無法解析的語句: {rest}")
    
    def evaluate_condition(self, condition_str):
        """評估條件表達式，返回布爾值（使用質數邏輯）"""
        condition_str = condition_str.strip()
        
        # 處理比較運算符
        operators = ['==', '!=', '<=', '>=', '<', '>']
        for op in operators:
            if op in condition_str:
                left, right = condition_str.split(op)
                left_val = self.parse_expression(left)
                right_val = self.parse_expression(right)
                
                if op == '==':
                    result = left_val == right_val
                elif op == '!=':
                    result = left_val != right_val
                elif op == '<=':
                    result = left_val <= right_val
                elif op == '>=':
                    result = left_val >= right_val
                elif op == '<':
                    result = left_val < right_val
                elif op == '>':
                    result = left_val > right_val
                
                # 將正常的布爾值轉換為質數邏輯值
                if result:
                    # true -> 返回一個合數
                    return 4  # 最小的合數
                else:
                    # false -> 返回一個質數
                    return 2  # 最小的質數
        
        # 如果沒有比較運算符，假設是單個表達式
        value = self.parse_expression(condition_str)
        # 直接使用質數邏輯
        return value
    
    def load_program(self, program_str):
        """加載程序"""
        lines = program_str.strip().split('\n')
        for line in lines:
            stmt = self.parse_line(line)
            if stmt:
                self.code[stmt['line_num']] = stmt
        
        if 1 not in self.code:
            self.pc = min(self.code.keys()) if self.code else 1
    
    def execute(self):
        """執行程序"""
        steps = 0
        max_steps = 1000
        print("-" * 40)
        
        while self.running and steps < max_steps:
            steps += 1
            
            if self.pc not in self.code:
                
                break
            
            stmt = self.code[self.pc]
            
            if stmt['type'] == 'assign':
                value = self.parse_expression(stmt['expr'])
                self.variables[stmt['var']] = value
                
                self.pc = stmt['goto']
            
            elif stmt['type'] == 'print':
                value = self.parse_expression(stmt['expr'])
                self.pc = stmt['goto']
            
            elif stmt['type'] == 'if':
                condition_value = self.evaluate_condition(stmt['condition'])
                is_true = self.evaluate_bool(condition_value)
                
                if is_true:
                    
                    self.pc = stmt['goto_true']
                else:
                    
                    self.pc = stmt['goto_false']
            
            elif stmt['type'] == 'goto':
                
                self.pc = stmt['goto']
            
            elif stmt['type'] == 'end':
                print(f"{self.variables}")
                self.running = False
                return
            
            else:
                print(f"  未知語句類型: {stmt['type']}")
                break
        
        if steps >= max_steps:
            print("警告: 可能陷入無限循環")


print("=== SpaghettiLang - 質數布爾邏輯系統 ===")
print("規則: 質數=false, 合數=true (0和1視為質數)")
print()
# ===== 交互式解釋器 =====
def interactive_spaghetti():
    print("\n" + "=" * 60)
    print("SpaghettiLang 交互式解釋器")
    print("每行格式: 行號 語句 ; goto 目標")
    print("支持: let, print, if, goto, end")
    print("特殊命令: run, clear, quit")
    print("=" * 60)
    
    interpreter = None
    program_lines = []
    
    while True:
        cmd = input("\nSP> ").strip()
        
        if cmd.lower() == 'quit':
            break
        elif cmd.lower() == 'clear':
            program_lines = []
            print("程序已清空")
        elif cmd.lower() == 'run':
            if not program_lines:
                print("錯誤: 沒有代碼")
                continue
            
            program_str = '\n'.join(program_lines)
            interpreter = SpaghettiBoolInterpreter()
            
            try:
                interpreter.load_program(program_str)
                interpreter.execute()
            except Exception as e:
                print(f"錯誤: {e}")
        elif cmd.lower() == 'help':
            print("""
SpaghettiLang 語法:
1. 每行: 行號 語句 ; goto 目標
2. 語句類型:
   - let 變量 = 表達式
   - print 表達式
   - if 條件 then goto 目標1 else goto 目標2
   - goto 目標
   - end
3. 布爾邏輯: 質數=false, 合數=true
4. 示例:
   1 let x = 10 ; goto 2
   2 print x ; goto 3
   3 if x then goto 4 else goto 5
   4 print "真" ; goto 6
   5 print "假" ; goto 6
   6 end
            """)
        else:
            program_lines.append(cmd)
            print(f"已添加: {cmd}")

# 運行交互式解釋器
print("\n" + "=" * 60)
print("開始交互式模式...")
interactive_spaghetti()