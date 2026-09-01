// FtoC.cpp : 此文件包含 "main" 函数。程序执行将在此处开始并结束。
//

#include <stdio.h>
int main()
{
    float f;
    float c;
    int nLower = 0;
    int nUpper = 300;
    int step = 20;
    f = nLower;
    while (f <= nUpper)
    {
        c = 5  * (f - 32)/9;
        printf("%.1f \t %.1f\n", c, f);
        f += step;
    }
    //打印数据格式测试
    int x = 100;
    printf("%06d\n", x);
    float y = 33.1f;
    printf("%.2f\n", y);
}

