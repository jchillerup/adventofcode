#include <stdio.h>
#include <stdint.h>

int main(int argc, char *argv[]) {
  char buf[1000000];
  
  FILE* fp = fopen("input-big", "r");
  fseek(fp, 0, SEEK_END);
  int fileSize = ftell(fp);

  rewind(fp);

  
  fread(buf, sizeof(char), fileSize, fp);

  printf("file size %d\n", fileSize);


  int direction = 1;
  int amount = 0;
  int i = 0;

  int state = 50;

  int zerocount = 0;
  
  while (buf[i] != 0) {
    char cc = buf[i];

    // The first char must be a direction
    if (buf[i] == 'L') { direction = -1; } else if (buf[i] == 'R') { direction = 1; } else { return 255; }
    i++;
    amount = 0;
    // Then we may proceed until we find a \n
    while (buf[i] != '\n') {
      amount = amount * 10 + (buf[i] - '0');

      i++;
    }

    // at this point we know there's a \n at our pointer, print stats and proceed
    if (buf[i] != '\n') { printf("b\n"); return 255; }

    state = ((state % 100) + ((direction * amount) % 100)) % 100;
    printf("boing %d %d => %d\n", direction, amount, state);

    if (state == 0) { zerocount++; }
    
    i++;
  }
  printf("exit: %d", zerocount);
  return 0;

}
