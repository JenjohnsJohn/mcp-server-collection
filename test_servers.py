import unittest
import servers


class Tools(unittest.IsolatedAsyncioTestCase):
    async def test_names(self):
        for server, name in [(servers.text, "count_words"), (servers.duration, "split_seconds")]:
            self.assertEqual([tool.name for tool in await server.list_tools()], [name])

    def test_examples(self):
        self.assertEqual(servers.count_words("tea   time"), 2)
        self.assertEqual(servers.split_seconds(90), {"minutes":1, "seconds":30})
        with self.assertRaises(ValueError):
            servers.split_seconds(-1)
