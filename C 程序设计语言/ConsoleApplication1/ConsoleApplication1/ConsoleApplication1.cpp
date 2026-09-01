#include <stdio.h>
#include <SDL2/SDL.h>
int main(int argc, char** argv)
{
	SDL_Init(SDL_INIT_EVERYTHING);
	SDL_CreateWindow("Hello SDL", 100, 100, 800, 600, 0);
	SDL_Delay(3000);
	SDL_Quit();	
	return 0;
}


