# Copyright 2026 emkay-voice
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""The Dragon's Egg: a voice adventure for ovos-skill-adventure.

A lonely dragon has shut all the world's voices inside an egg in its lair.
Find the glass key (open), the feather key (free) and the shadow key
(private), open the dragon's door, calm the dragon with a lullaby and carry
the egg home - while the dragon's eye glows red whenever it speaks. The
adventure is data (adventure.json, locale/<lang>/adventure.json,
pictures/*.svg); ovos-skill-adventure finds it through the entry point
"ovos.adventure" and plays it.
"""
from pathlib import Path


def folder():
    """Where the adventure's files are."""
    return Path(__file__).resolve().parent
