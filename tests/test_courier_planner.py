import unittest
from courier_planner import Parcel,insertion_sort,knapsack,build_graph,dijkstra,reconstruct_path,nearest_neighbour_tour,insertion_sort_numbers

class TestCourierPlanner(unittest.TestCase):
    def setUp(self):
        self.items=[Parcel("A","North",2,3,4,40),Parcel("B","East",5,2,3,50),Parcel("C","West",5,1,2,60)]
    def test_sort_priority_and_deadline(self):
        self.assertEqual([p.parcel_id for p in insertion_sort(self.items)],["C","B","A"])
    def test_knapsack(self):
        selected,value=knapsack(self.items,5)
        self.assertEqual(value,110)
        self.assertEqual(sum(p.weight for p in selected),5)
    def test_dijkstra_and_path(self):
        g=build_graph([("Hub","A",5),("Hub","B",2),("B","A",1)])
        d,prev=dijkstra(g,"Hub")
        self.assertEqual(d["A"],3)
        self.assertEqual(reconstruct_path(prev,"A"),["Hub","B","A"])
    def test_tour(self):
        g=build_graph([("Hub","A",2),("A","B",3),("B","Hub",4)])
        route,distance=nearest_neighbour_tour(g,"Hub")
        self.assertEqual(route,["Hub","A","B","Hub"])
        self.assertEqual(distance,9)
    def test_numeric_sort(self):
        self.assertEqual(insertion_sort_numbers([4,1,3,1]),[1,1,3,4])

if __name__=="__main__": unittest.main()
