import allure
import pytest
from pages.main_page import MainPage
from data import QuestionsData
from urls import MAIN_URL

@allure.feature('Вопросы о важном')
class TestQuestions:

    @allure.title('Проверка вопроса с индексом {index}')
    @pytest.mark.parametrize('index, expected_answer', QuestionsData.questions_and_answers)
    def test_question_answer(self, driver, index, expected_answer):
        main_page = MainPage(driver)
        main_page.open(MAIN_URL)
        main_page.accept_cookies()
        main_page.click_question_by_index(index)
        actual = main_page.get_answer_text_by_index(index)
        assert actual == expected_answer, f"Ожидалось: '{expected_answer}', получено: '{actual}'"
