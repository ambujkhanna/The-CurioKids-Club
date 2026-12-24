import json, os, sys, tempfile, unittest
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,os.path.join(ROOT,"pipeline"))
from episode_queue import sort_episodes
class EpisodeQueueTests(unittest.TestCase):
 def test_seeded_main_queue_includes_new_ids(self):
  with tempfile.TemporaryDirectory() as root:
   folder=os.path.join(root,"episodes");os.makedirs(folder);seed="test-seed"
   json.dump({"version":1,"seed":seed,"order":["ep002"]},open(os.path.join(folder,"queue_order.json"),"w"))
   eps=[{"id":"ep002","order":99},{"id":"ep003","order":1},{"id":"ep113"}]
   got=[e["id"] for e in sort_episodes(eps,root,folder)]
   def rank(eid):
    h=2166136261
    for byte in f"{seed}:{eid}".encode():h=((h^byte)*16777619)&0xffffffff
    return h
   self.assertEqual(got,sorted(["ep002","ep003","ep113"],key=lambda x:(rank(x),x)))
 def test_other_queues_keep_legacy_order(self):
  with tempfile.TemporaryDirectory() as root:
   folder=os.path.join(root,"library","science");os.makedirs(os.path.join(root,"episodes"))
   json.dump({"version":1,"seed":"test","order":[]},open(os.path.join(root,"episodes","queue_order.json"),"w"))
   eps=[{"id":"later","order":2},{"id":"first","order":1},{"id":"plain"}]
   self.assertEqual([e["id"] for e in sort_episodes(eps,root,folder)],["first","later","plain"])
 def test_missing_queue_file_uses_legacy_order(self):
  with tempfile.TemporaryDirectory() as root:
   folder=os.path.join(root,"episodes");os.makedirs(folder);eps=[{"id":"b","order":2},{"id":"a","order":1}]
   self.assertEqual([e["id"] for e in sort_episodes(eps,root,folder)],["a","b"])
if __name__=="__main__":unittest.main()
