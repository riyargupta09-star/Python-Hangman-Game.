"""Unit tests for the console Hangman game."""

import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

import hangman


class TestHangman(unittest.TestCase):
    """Tests covering game configuration, formatting, validation, and outcomes."""

    def test_scope_constants(self) -> None:
        self.assertEqual(len(hangman.WORDS), 5)
        self.assertTrue(all(word.isalpha() for word in hangman.WORDS))
        self.assertEqual(hangman.MAX_WRONG_GUESSES, 6)

    def test_format_word_progress(self) -> None:
        self.assertEqual(hangman.format_word_progress("apple", []), "_ _ _ _ _")
        self.assertEqual(
            hangman.format_word_progress("apple", ["p", "e"]),
            "_ p p _ e",
        )

    def test_win_with_case_and_whitespace(self) -> None:
        inputs = [" A ", "P", "L", "e"]
        output = io.StringIO()
        with (
            patch("random.choice", return_value="apple"),
            patch("builtins.input", side_effect=inputs),
            redirect_stdout(output),
        ):
            won = hangman.play_hangman()

        self.assertTrue(won)
        text = output.getvalue()
        self.assertIn("Word: a p p l e", text)
        self.assertIn("Congratulations! You guessed the word: apple", text)

    def test_loss_after_six_wrong_guesses(self) -> None:
        wrong_inputs = ["b", "c", "d", "f", "g", "h"]
        output = io.StringIO()
        with (
            patch("random.choice", return_value="apple"),
            patch("builtins.input", side_effect=wrong_inputs),
            redirect_stdout(output),
        ):
            won = hangman.play_hangman()

        self.assertFalse(won)
        text = output.getvalue()
        self.assertIn("Game over! You ran out of guesses. The word was: apple", text)

    def test_invalid_and_duplicate_inputs_do_not_consume_attempts(self) -> None:
        # Invalid inputs and repeats should not count toward the 6-guess limit.
        inputs = ["", "1", "ab", "!", "é", "b", "b", "A", "a", "p", "l", "e"]
        output = io.StringIO()
        with (
            patch("random.choice", return_value="apple"),
            patch("builtins.input", side_effect=inputs),
            redirect_stdout(output),
        ):
            won = hangman.play_hangman()

        self.assertTrue(won)
        text = output.getvalue()
        self.assertIn("Please enter a single letter (a-z).", text)
        self.assertIn("You already guessed 'b'. Try a different letter.", text)
        self.assertIn("You already guessed 'a'. Try a different letter.", text)

    def test_win_after_five_wrong_guesses(self) -> None:
        inputs = ["b", "c", "d", "f", "g", "a", "p", "l", "e"]
        output = io.StringIO()
        with (
            patch("random.choice", return_value="apple"),
            patch("builtins.input", side_effect=inputs),
            redirect_stdout(output),
        ):
            won = hangman.play_hangman()

        self.assertTrue(won)
        self.assertIn("Incorrect guesses left: 1", output.getvalue())

    def test_eof_exits_gracefully(self) -> None:
        output = io.StringIO()
        with (
            patch("random.choice", return_value="apple"),
            patch("builtins.input", side_effect=EOFError),
            redirect_stdout(output),
        ):
            won = hangman.play_hangman()

        self.assertFalse(won)
        self.assertIn("Game interrupted.", output.getvalue())

    def test_empty_word_list_raises(self) -> None:
        with self.assertRaises(ValueError):
            hangman.play_hangman(words=[])


if __name__ == "__main__":
    unittest.main()
