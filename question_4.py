import random

# 4. (40 marks) User Defined Data Structure
    # The code for this question must be written in the provided file question_4.py.
    # The aim of this question is to model a simplified version of a game. The game consists of a
    # set of tiles that are drawn from a bag each round by a player. The player then places the
    # tile down against other placed tiles in such a way as to expand or create new features.
    # Tiles can only be placed next to existing pieces and must extend the existing feature on all
    # adjacent tiles. Tiles can be rotated to match the features of placed tiles.
    # Tiles are drawn randomly from a bag and only a single tile is drawn by each player for their
    # turn. The first tile placed is considered to be the starting point and has the coordinates(0,0). 
    # All other tiles are placed in relation to this tile. Tiles can have both positive and
    # negative coordinates depending on where they are placed.
    # Each tile has four sides, and on each side there is a feature. There can be different features
    # on each side, or the same on all sides. All sides must have a feature. 
    # The features are as follows and are represented as letters on each side of the tile:
        # • City – ‘C’
        # • Road – ‘R’
        # • Field – ‘F’

# (i) [10 marks] Implement a class GameTile that represents a single tile piece as follows:
    # An __init__ method that takes a list as a parameter, to store the features on the
    # four sides of the title. Each feature is represented by its respective letter and must be
    # in the order north, east, south and west. For example, the features: ['C', 'C',
    # 'R', 'R'] has a city feature on the north and east sides, and a road feature on the
    # south and west sides. This should be stored in the attribute _features.
    # The __init__ method should define two additional attributes:
        # • _coordinates that is initialised to an empty list. This will be used to store
            # the coordinates of the tile when it is placed on the game board, as positive or
            # negative integers for the x and the y axis respectively, e.g. [1,3].
        # • _orientation that is initialised to 0. This integer value will represent the
            # number of clockwise rotations of the tile from 0 to 3 only.
    # This class should define a read only property for the attributes _features,
    # and _orientation.
    # This class should define read and write properties for _coordinates. The write
    # property should check that the list parameter contains only two integer values. Raise a
    # ValueError if the list does not contain two values, and a TypeError if these are
    # not integers.
    # Finally, the class should define a __str__ function that produces a string
    # representation of the tile containing the features, coordinates and orientation in that
    # order. For example:
        # >>> features_1 = ['C','C','R','R']
        # >>> tile_1 = GameTile(features_1)
        # >>> print(tile_1)
        # <C,C,R,R,None,0>

# (ii) [5 marks] In the GameTile class define a function called rotate that takes a
    # Boolean parameter and updates the _orientation attribute. The value True
    # indicates that the tile should be turned clockwise by one position and False to indicate
    # anticlockwise by one position. A tile that is rotated 4 times in either direction will
    # return to its original orientation. For example:
        # >>> tile_1 = GameTile(['C','C','R','R'])
        # >>> print(tile_1)
        # <C,C,R,R,None,0>
        # >>> tile_1.rotate(True)
        # >>> tile_1.rotate(True)
        # >>> print(tile_1)
        # <C,C,R,R,None,2>
        # >>> tile_1.rotate(False)
        # >>> print(tile_1)
        # <C,C,R,R,None,1>
    # Then define a function called rotated_features that returns a list of the
    # GameTiles features given the tiles current _orientation. For example:
        # >>> tile_1 = GameTile(['C','C','R','R'])
        # >>> print(tile_1)
        # <C,C,R,R,None,0>
        # >>> tile_1.rotate(True)

class GameTile:
    def __init__(self, features:list[str]) -> None:
        self._features = features
        self._coordinates = []
        self._orientation = 0

    def __str__(self) -> str:
        coords_str = self.coordinates if self._coordinates else None
        return f"<{",".join(self._features)},{coords_str},{self._orientation}>"
    
    def rotate(self, direction) -> None:
        if direction:
            if self._orientation == 3:
                self._orientation = 0
            else:
                self._orientation += 1
        else:
            if self._orientation == 0:
                self._orientation = 3
            else:
                self._orientation -= 1

    def rotated_features(self) -> list[str]:
        features_image = self._features[:]
        for f in range(len(features_image)):
            new_index = (f + self._orientation) % 4
            features_image[new_index] = self._features[f]
        return features_image

    @property
    def features(self):
        return self._features
    
    @property
    def orientation(self):
        return self._orientation
    
    @property
    def coordinates(self):
        return self._coordinates
    
    @coordinates.setter
    def coordinates(self, new_coordinates:list[int]):
        if len(new_coordinates) != 2:
            raise ValueError("The list of coordinates must contain exactly two values.")
        
        if not all(type(c) == int for c in new_coordinates):
            raise TypeError("Coordinates in the list must be integers.")
        
        self._coordinates = new_coordinates

# (iii) [10 marks] Write a class named BagOfTiles that implements an __init__
    # method that takes no parameters and initialises a list attribute called _bag to an
    # empty list. This list will store the tiles generated within this class.
    # This class should define a read only property for the _bag attribute.
    # Define a procedure called generate that utilises the GameTile class to create a set
    # of 18 tiles to the following constraints:
        # • 6 tiles that each have the same feature on all sides (2 of each combination)
        # • 6 tiles that have the same feature on opposite sides (2 of each
            # combination)
        # • 6 tiles that have the same feature on adjacent sides (2 of each combination)
            # Each tile should be added to the _bag attribute.
    # Define a method called draw that randomly selects a tile from the bag. This method
    # should also set the initial orientation of the drawn tile randomly. When a tile is drawn
    # it should be permanently removed from the bag. This function should return the
    # GameTile object that is selected.
    # Define a method called is_empty that returns True if there are no GameTiles left
    # in the _bag, and returns False if otherwise.

class BagOfTiles:
    def __init__(self) -> None:
        self._bag = []

    def generate(self) -> None:
        FEATURES = ['C', 'R', 'F']
        
        for f in FEATURES:
            for _ in range(2):
                self._bag.append(GameTile([f, f, f, f]))
        
        for i in range(len(FEATURES)):
            for j in range(i + 1, len(FEATURES)):
                f1 = FEATURES[i]
                f2 = FEATURES[j]
                for _ in range(2):
                    self._bag.append(GameTile([f1, f2, f1, f2]))

        for i in range(len(FEATURES)):
            for j in range(i + 1, len(FEATURES)):
                f1 = FEATURES[i]
                f2 = FEATURES[j]
                for _ in range(2):
                    self._bag.append(GameTile([f1, f1, f2, f2]))

    def draw(self):
        tile = random.choice(self._bag)
        self._bag.remove(tile)
        tile._orientation = random.randint(0, 3)
        return tile
    
    def is_empty(self):
        return len(self._bag) == 0

    @property
    def bag(self):
        return self._bag
    
# (iv) [15 marks] Write a class named GameBoard that implements an __init__ method
    # that takes a single GameTile as a parameter. This method should initialise two
    # attributes called _board and _available_spaces, each as a list. _board
    # stores the titles that have been placed, and _available_spaces the spaces that
    # become available as each title is placed. The GameTile should have its
    # coordinates updated to [0,0] and be added to the _board in the orientation
    # that it was drawn.
    # This class should define a procedure called _update_spaces that takes a GameTile
    # as a single parameter. This procedure is always called when a new GameTile is
    # added to the _board, including in the __init__ method. In Figure 1 above, the
    # white spaces are valid places for a GameTile to be placed. Those that are hashed are
    # not valid spaces. This should update the _available_spaces attribute, with all
    # new spaces that become available when a GameTile is placed, as well as remove the
    # space where a new GameTile has been placed.
    # Define a method possible_moves that takes a GameTile as the single
    # parameter. This method should return a list of all valid coordinates where a tile can be
    # placed, and the valid orientations of the tile, given the available spaces and features on
    # the _board. The returned list should contain coordinates followed by all valid
    # orientations or an empty list if there are none. For example:
        # [[x,y, orientations],[x,y, orientations]]
        # [[1,2,0,2],[2,3,3,0,1,2]]
    # You may need to define helper functions within the class GameBoard to support the
    # possible_moves method. However, you should not change any of the existing
    # functions/methods as defined above.
    # Finally define a method called place that takes three parameters: a GameTile, a list
    # containing a set of coordinates, and the tile’s orientation. This method should add the
    # given GameTile to the _board, updating the GameTile’s state. This should raise
    # a ValueError if the coordinates are not valid, i.e. they are not available, and all
    # game states should remain unchanged.

class GameBoard:
    def __init__(self, tile):
        self._board = []
        self._available_spaces = []

        tile.coordinates = [0, 0]
        self._board.append(tile)

        self._update_spaces(tile)

    def _update_spaces(self, tile):
        x, y = tile.coordinates

        neighbours = [
            [x, y + 1],
            [x + 1, y],
            [x, y - 1],
            [x - 1, y]
        ]

        if tile.coordinates in self._available_spaces:
            self._available_spaces.remove(tile.coordinates)

        occupied = [t.coordinates for t in self._board]

        for space in neighbours:
            if space not in occupied and space not in self._available_spaces:
                self._available_spaces.append(space)

    def _tile_at(self, coords):
        for tile in self._board:
            if tile.coordinates == coords:
                return tile
        return None

    def _matches(self, tile, coords):
        x, y = coords
        checks = [
            ([x, y + 1], 2, 0),
            ([x + 1, y], 3, 1),
            ([x, y - 1], 0, 2),
            ([x - 1, y], 1, 3)
        ]

        tile_feats = tile.rotated_features()

        for pos, neigh_side, tile_side in checks:
            neighbour = self._tile_at(pos)
            if neighbour:
                if neighbour.rotated_features()[neigh_side] != tile_feats[tile_side]:
                    return False
        return True

    def possible_moves(self, tile):
        moves = []

        for space in self._available_spaces:
            valid_orientations = []

            for orientation in range(4):
                tile._orientation = orientation
                if self._matches(tile, space):
                    valid_orientations.append(orientation)

            if valid_orientations:
                moves.append(space + valid_orientations)

        return moves

    def place(self, tile, coords, orientation):
        if coords not in self._available_spaces:
            raise ValueError("Invalid placement coordinates")

        tile._orientation = orientation
        if not self._matches(tile, coords):
            raise ValueError("Invalid placement")

        tile.coordinates = coords
        self._board.append(tile)
        self._update_spaces(tile)