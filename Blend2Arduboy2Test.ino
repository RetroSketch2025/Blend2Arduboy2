#include <Arduboy2.h>

Arduboy2 arduboy;

// insert copied bitmap here


void setup() {
  arduboy.begin();
  arduboy.setFrameRate(60);
}

void loop() {
  if (!arduboy.nextFrame()) return;
  arduboy.clear();

  arduboy.drawBitmap(0, 0, model_bitmap1, 128, 64, WHITE);

  arduboy.display();
}