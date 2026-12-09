# build: make -C compute/xcc   (or: gcc -O2 -std=gnu99 -o compute/xcc/xccl compute/xcc/xccl.c)
CFLAGS = -O2 -std=gnu99 -Wall
xccl: xccl.c
	gcc $(CFLAGS) -o xccl xccl.c
clean:
	rm -f xccl
