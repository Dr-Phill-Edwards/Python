import unittest
from .card import Card, Rank, Suit, CardError
from .hand import Hand, HandError

class TestPoker(unittest.TestCase):
    def testBadCard(self):
        with self.assertRaises(CardError):
            Card("0G")

    def testCard(self):
        self.assertEqual(str(Card("AS")), "Ace of Spades")

    def testCardId(self):
        self.assertEqual(Card("AS").id, "AS")

    def xtestBadHand(self):
        with self.assertRaises(HandError):
            Hand("2C 2D 6S 6S JD")

    def xtestValidHand(self):
        cards = "AC 2D 6H 6S JD"
        hand = Hand(cards)
        self.assertEqual(str(hand), cards)

    def xtestPair(self):
        hand = Hand("2C 7D 6H 2S JD")
        self.assertTrue(hand.IsPair())

    def xtestTwoPair(self):
        hand = Hand("2C 2D 6H 6S JD")
        self.assertTrue(hand.IsTwoPair())

    def xtestTriple(self):
        hand = Hand("6C 2D 6H 6S JD")
        self.assertTrue(hand.IsTriple())
