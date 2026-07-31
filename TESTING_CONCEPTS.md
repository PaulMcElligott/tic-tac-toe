# Testing Concepts & Paradigms

Universal testing principles that apply to **any project**, in **any language**.

**Note:** For project-specific examples, see `TESTING_BASICS.md`

---

## 🎯 The Testing Pyramid Strategy

### The Testing Pyramid 🔺

```
        /\
       /E2E\        End-to-End Tests (5%)
      /______\      - Simulate real user workflows
      /      \
     /Integration\  Integration Tests (15%)
    /__________\   - Test modules working together
    /          \
   /Unit Tests  \ Unit Tests (80%)
  /______________\  - Test individual functions
```

**Universal principle:** Most tests should be fast (unit), fewer mid-level (integration), least E2E.

**Why?** 
- Unit tests run in milliseconds → fast feedback
- Integration tests take seconds → slower feedback
- E2E tests take minutes → slow feedback

---

## 📊 The Five Types of Tests

### 1. **Unit Tests** 
**Definition:** Test a single function or method in isolation.

**Characteristics:**
- ✅ Very fast
- ✅ Easy to debug
- ✅ Test one thing only
- ✅ Should pass/fail instantly

**When:** Always. These are your foundation.

---

### 2. **Integration Tests**
**Definition:** Test how multiple units work **together**.

**Characteristics:**
- 🚗 Medium speed
- 🚗 More realistic than unit tests
- 🚗 Harder to debug (more moving parts)
- 🚗 Test interactions, not individual pieces

**When:** After unit tests pass. Verify modules communicate correctly.

---

### 3. **End-to-End (E2E) Tests**
**Definition:** Test the **entire system** from user input to final output.

**Characteristics:**
- 🐢 Very slow
- 🐢 Most realistic (matches real usage)
- 🐢 Hardest to debug
- 🐢 Brittle (fail easily)

**When:** Sparingly. Use for critical user paths only.

---

### 4. **Regression Tests**
**Definition:** Re-run old tests after fixing a bug to make sure it doesn't reappear.

**Pattern:**
```
Bug Found → Write failing test → Fix bug → Test passes → Keep test forever
```

**When:** Every time you fix a bug.

---

### 5. **Edge Case / Boundary Tests**
**Definition:** Test unusual but valid inputs and scenarios.

**Examples:**
- Empty arrays/strings
- Negative numbers
- Zero
- Maximum values
- Special characters
- Null/None values

**When:** When your function handles variable inputs.

---

## 🔄 Testing Methodologies

### ✍️ Test-Driven Development (TDD)
**The Red-Green-Refactor Cycle**

```
1. RED    → Write a failing test
2. GREEN → Write code to make test pass
3. REFACTOR → Clean up the code
4. REPEAT
```

**Mindset:** Test first, code second.

**Benefits:**
- ✅ Think about requirements upfront
- ✅ Code is testable by design
- ✅ Potentially 100% code coverage

**Challenge:** Requires discipline.

---

### 🎭 Behavior-Driven Development (BDD)
**Write tests in human-readable language**

```gherkin
Feature: User Login
  Scenario: Valid credentials
    Given the user is on the login page
    When they enter valid email and password
    Then they should be redirected to the dashboard
```

**Use when:** Non-technical stakeholders need to understand tests.

**Tools:** Cucumber, Behave

---

## 🏗️ Universal Testing Principles

### 1. The AAA Pattern (Arrange-Act-Assert)
Every test should follow this structure:

```python
def test_user_login():
    # ARRANGE - Set up initial state
    user = create_user(name="Alice", password="secret")
    
    # ACT - Do something
    result = user.login(password="secret")
    
    # ASSERT - Check the result
    assert result == True
```

**Why:** Consistent structure makes tests readable.

---

### 2. Test Independence
**Rule:** Each test must work standalone.

❌ **Bad:**
```python
def test_first():
    database.insert(data)  

def test_second():
    # Depends on test_first running first!
    result = database.query(data)
```

✅ **Good:**
```python
def test_first():
    database.insert(data)
    assert database.query(data) is not None

def test_second():
    database.insert(other_data)
    assert database.query(other_data) is not None
```

---

### 3. One Assertion Per Test (Ideally)
**Rule:** Test one thing per test.

❌ **Bad:**
```python
def test_user_logic():
    user.signup()
    assert user.email == "test@test.com"  # Test 1
    user.login()
    assert user.is_authenticated == True  # Test 2
    user.update_profile()
    assert user.name == "New Name"  # Test 3
```

✅ **Good:**
```python
def test_signup():
    user.signup()
    assert user.email == "test@test.com"

def test_login():
    user.login()
    assert user.is_authenticated == True

def test_update_profile():
    user.update_profile()
    assert user.name == "New Name"
```

**Benefits:**
- Clear what each test checks
- When test fails, you know exactly what broke
- Easier to debug

---

### 4. Descriptive Test Names
**Rule:** Name should answer "What does this test?"

❌ **Bad names:**
- `test1`
- `test_user`
- `test_func`

✅ **Good names:**
- `test_user_cannot_login_with_wrong_password`
- `test_empty_list_returns_zero_length`
- `test_database_raises_error_on_duplicate_key`

---

### 5. Avoid Test Interdependencies
**Rule:** Tests should NOT depend on execution order.

❌ **Anti-pattern:**
```python
class TestBankAccount:
    def test_1_create_account(self):
        self.account = BankAccount()
    
    def test_2_deposit(self):
        # Only works if test_1 ran first!
        self.account.deposit(100)
```

✅ **Better:**
```python
class TestBankAccount:
    def setUp(self):  # Runs BEFORE each test
        self.account = BankAccount()
    
    def test_deposit(self):
        self.account.deposit(100)
        assert self.account.balance == 100
```

---

## 🎲 Common Testing Anti-Patterns

| Anti-Pattern | Problem | Solution |
|--------------|---------|----------|
| **No tests** | No confidence | Start with unit tests |
| **Too many E2E tests** | Slow test suite | Use pyramid: 80% unit |
| **Test implementation, not behavior** | Tests break on refactor | Test what it does |
| **Overly complex tests** | Hard to maintain | Keep tests simple |
| **No edge case tests** | Miss obvious bugs | Test boundaries |
| **Mocking everything** | Tests unrealistic | Mock only dependencies |
| **No test names** | Can't tell what failed | Use descriptive names |

---

## 🚀 Testing Best Practices

1. **Run tests frequently** → After every code change
2. **Keep tests fast** → Slow tests get skipped
3. **Test behavior, not implementation** → Refactor without breaking tests
4. **Use clear assertions** → Error messages should be obvious
5. **Test one thing per test** → Easy to find what broke
6. **Keep tests DRY** → Use setup/teardown to reduce repetition
7. **Test edge cases** → Empty, null, negative, zero, max values
8. **Document why tests exist** → Not just what they test
9. **Treat tests as code** → Refactor and improve them
10. **Run all tests before pushing** → No broken code to repo

---

## 📋 Deciding What Type of Test to Write

**Ask yourself:**

| Question | Answer | Test Type |
|----------|--------|-----------|
| Does it test ONE function/method? | Yes | **Unit** |
| Does it test multiple modules together? | Yes | **Integration** |
| Does it simulate a real user workflow? | Yes | **E2E** |
| Am I testing for a bug that happened? | Yes | **Regression** |
| Am I testing weird/unusual inputs? | Yes | **Edge Case** |

---

## 🧪 Test Coverage

**Definition:** What percentage of your code is executed by tests?

**Targets:**
- 🚩 Below 50% → Risky
- 🟡 50-80% → Good
- 🟢 80%+ → Excellent
- 🏆 100% → All paths tested

**Key insight:** High coverage ≠ good tests. A test can run code without actually testing it.

---

## 🔍 Testing vs. Quality Assurance (QA)

| Testing | QA |
|---------|-----|
| Developers | Professional testers |
| Automated | Often manual |
| Functionality | User experience |
| Technical | Non-technical |
| Fast feedback | Comprehensive |

**Both needed.** Testing finds code bugs. QA finds user experience problems.

---

## 📚 Next Steps

1. **Learn by doing** → Write tests for your code
2. **Try TDD** → Red-green-refactor cycle
3. **Study failing tests** → Understand why they fail
4. **Read others' tests** → Learn approaches
5. **Practice** → Test every new function

See `TESTING_BASICS.md` for project-specific examples.

---