---
title: Tăng trưởng nhập vào sự trộn
source: content/F5-mathematical-models-in-biology/13-space/03-growth-joins-the-mixing.md
source_hash: "4ab5b9af"
translator: agent:f5-ch13
reviewed_by: ""
---

Hãy trở lại dãy ô, lần này có chuột xạ hương thay cho ốc sên. Mỗi ô là một đoạn sông có chỗ cho 100 con. Ô đầu tiên đầy, mọi ô khác trống, và bên trái ô đầu tiên là một bức tường.

Trong mỗi bước có hai việc xảy ra, việc này sau việc kia:

1. *Tăng trưởng.* Một ô có $N$ con được thêm $0.5 \, N \, (1 - N/100)$ con. Đây là [[logistic-growth>|tăng trưởng logistic]], mà Chương 4, Giới hạn của tăng trưởng, kể đầy đủ: một số nhỏ tăng thêm một nửa trong một bước, còn một ô đã đầy thì không tăng nữa.
2. *Trộn.* Một phần tư của mỗi ô đi sang mỗi phía. Ở bức tường, phần tư đáng lẽ sang trái thì ở lại.

Hãy tính hai bước bằng tay. Ở bước 1, ô đầy không tăng. Rồi một phần tư của nó sang phải: 75 và 25. Ở bước 2, 75 con tăng thành 84,4 và 25 con tăng thành 34,4. Sau khi trộn, ô thứ nhất còn $0.75 \times 84.4 + 0.25 \times 34.4 = 71.9$ và ô thứ hai có $0.25 \times 84.4 + 0.5 \times 34.4 = 38.3$.

| Bước | Ô 1 | Ô 2 | Ô 3 | Ô 4 | Ô 5 | Ô 6 | Ô 7 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 100 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 75,0 | 25,0 | 0 | 0 | 0 | 0 | 0 |
| 2 | 71,9 | 38,3 | 8,6 | 0 | 0 | 0 | 0 |
| 3 | 74,0 | 48,7 | 18,8 | 3,1 | 0 | 0 | 0 |
| 5 | 82,5 | 66,8 | 40,9 | 17,0 | 4,1 | 0,4 | 0 |
| 8 | 93,3 | 86,7 | 71,6 | 49,1 | 25,8 | 9,7 | 2,4 |

Với ốc sên, ô giữa mất dần suốt. Ở đây các ô phía sau đầy trở lại, và rìa tiến lên. Ở bước 3, ô thứ hai đầy được một nửa, và ở bước 8 là ô thứ tư.

## Phương trình

Mật độ ở một nơi thay đổi vì hai lí do, và hai thay đổi ấy cộng lại:

$$ \frac{\partial N}{\partial t} = \underbrace{D \, \frac{\partial^2 N}{\partial x^2}}_{\text{moving}} + \underbrace{rN\left(1 - \frac{N}{K}\right)}_{\text{births and deaths}}. $$ {#eq:f5-13-fisher}

Phần thứ nhất là di chuyển (*moving*), phần thứ hai là sinh và chết (*births and deaths*). Ở đây $r$ là tốc độ tăng trưởng tính trên mỗi con khi có ít con, và $K$ là mật độ mà ở đó số sinh và số chết cân bằng.

::: definition def:f5-13-reaction-diffusion (Phương trình phản ứng khuếch tán) {lean="none: a name for a kind of model, not a statement of mathematics"}
Một **phương trình phản ứng khuếch tán** nói mật độ ở mỗi nơi thay đổi theo thời gian ra sao: do khuếch tán từ nơi này sang nơi khác, và do một quy tắc cho những gì được tạo ra và mất đi ngay tại nơi ấy.
:::

Từ *phản ứng* đến từ hoá học. Với động vật, nó nghĩa là sinh và chết. Quy tắc tại chỗ là một [[rate-equation|phương trình tốc độ]] thuộc loại mà Chương 3, Tốc độ thay đổi, viết cho một ô duy nhất. Vậy mỗi nơi trên bản đồ là một ô, và khuếch tán buộc các ô lại với nhau.

Hãy thử phương trình ở những chỗ bạn đã biết câu trả lời.

- *Không ai di chuyển*, $D = 0$. Mỗi nơi tăng theo [[logistic-equation|phương trình logistic]] của Chương 4, dù các nơi bên cạnh làm gì.
- *Không ai sinh ra và không ai chết*, $r = 0$. Còn lại là khuếch tán của @mod:f5-13-diffusion.
- *Mật độ ở đâu cũng như nhau.* Khi ấy không có độ uốn, và cả bản đồ tăng như một cái ao được trộn đều.

@fig:f5-13-front cho thấy máy tính tìm được gì ở giữa những trường hợp ấy, với $r = 1.1$ mỗi năm và $D = 27.5$ kilômét vuông mỗi năm. Phía sau rìa, đất đã đầy, phía trước còn trống, và ở giữa là một con dốc có hình dạng gần như nhau trong mỗi bức tranh.

::: figure fig:f5-13-front {fig=f5-13-front width=1 alt="Mật độ so với giới hạn, từ 0 đến 1, theo khoảng cách dọc một đường thẳng từ 0 đến 280 km. Năm đường cong cùng hình chữ S, cao ở bên trái và hạ xuống không, đứng nối nhau cho các năm 5, 10, 15, 20 và 25. Chúng cắt mức một nửa ở 38, 86, 138, 190 và 244 km. Một đường đứt nét đánh dấu một nửa."}
Một mặt sóng ở năm thời điểm, do một chương trình máy tính nhỏ tính từ @eq:f5-13-fisher với $r = 1.1$ mỗi năm và $D = 27.5$ km² mỗi năm. Lúc đầu, 5 kilômét đầu tiên đã đầy. Các con số được chọn cho hợp với chuột xạ hương, và không con chuột nào được đếm cho hình này.
:::

## Một gene biết đi

Năm 1937, Ronald Fisher hỏi về một *gene* [@fisher1937]. Allele là một trong các phiên bản của một gene, tức [[allele>|allele]] của Tập G1. Người, chuột hay ốc sên sống dọc một bờ biển, và tại một điểm xuất hiện một allele mới cho người mang nó một lợi thế nhỏ. Nó đi xa như thế nào?

Gọi $p$ là tỉ lệ của allele mới ở một nơi. Trong mỗi thế hệ, cha mẹ và con cái dời chỗ một chút. Đó là phần thứ nhất của phương trình. Và ở nơi hai allele gặp nhau, allele tốt hơn thắng dần nhờ [[natural-selection>|chọn lọc tự nhiên]]. Đây là phần thứ hai:

$$ \frac{\partial p}{\partial t} = D \, \frac{\partial^2 p}{\partial x^2} + s\,p(1-p). $$

Ở đây $s$ là lợi thế trong một thế hệ. Nếu mọi cá thể đều có allele ấy hoặc không cá thể nào có, $p(1-p)$ bằng không, vì khi đó không có gì để chọn. Với $p = N/K$ và $s = r$, ta lại có @eq:f5-13-fisher. Allele mới xâm chiếm allele kia, như chuột xạ hương xâm chiếm vùng đất trống.

Cùng năm ấy, ba nhà toán học ở Moskva là Andrei Kolmogorov, Ivan Petrovsky và Nikolai Piskunov bắt tay vào cùng câu hỏi. Họ chứng minh một phương trình như thế dẫn đến đâu về lâu dài [@kolmogorov1937].

::: check chk:f5-13-one-box-by-hand
Hãy tính ô 3 của bảng ở bước 3. Trước bước ấy nó có 8,6, ô 2 có 38,3 và ô 4 có 0.
:::

::: check chk:f5-13-which-part
Trong mỗi trường hợp, bạn đổi phần nào của @eq:f5-13-fisher, và đổi ra sao? (a) Một con đường giúp các con vật vượt qua núi. (b) Ít con non sống qua mùa đông hơn. (c) Các ao nhỏ hơn và chứa được ít con hơn.
:::
