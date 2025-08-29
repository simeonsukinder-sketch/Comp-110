"""Simulates a river ecosystem with Bears and Fish over one week."""

from exercises.ex07.river import River

__author__ = "730772231"

my_river = River(num_fish=10, num_bears=2)
# LV that creates a new River with 10 Fish and 2 Bears
my_river.view_river()
# Initial status of the river
my_river.one_river_week()
# One week in given river
