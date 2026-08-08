#include <stdio.h>
#include <unistd.h>
#include <sys/wait.h>
#include <stdlib.h>

int main()
{
    pid_t pid = fork();

    if (pid < 0)
    {
        perror("error");
        return 1;
    }
    else if (pid == 0)
    {
        printf("father: %d\n", getpid());
        exit(0);
    }
    else
    {
        printf(" son: %d\n", pid);
        kill(pid, SIGKILL);
        wait(NULL);

        char *args[] = {"ls", "-l", NULL};
        char *env[] = {NULL};
        execve("/bin/ls", args, env);
        perror("execve failed");
        return 1;
    }

    return 0;
}