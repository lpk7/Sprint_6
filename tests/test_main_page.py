import allure
import pytest
import data


@allure.title("Проверка вопросов")
@allure.description("Открытие ответа на вопрос и проверка соответствия текста")
class TestMainPage:

    @pytest.mark.parametrize("num", data.QUESTIONS_NUM)
    def test_check_question_with_answer(self, num, main_page):
        main_page.click_on_question(num)
        assert main_page.check_question_with_answer(num) == data.ANSWER_TEXT[num]
