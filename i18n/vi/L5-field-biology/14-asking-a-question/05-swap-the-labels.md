---
title: Đổi nhãn
source: content/L5-field-biology/14-asking-a-question/05-swap-the-labels.md
source_hash: "e7d8446c"
translator: agent:l5-ch14
reviewed_by: ""
---

"Hai con ngõ lúc nào chẳng khác nhau một chút", em trai của Mai nói. "Anh chị có thể ra con số 2,2 ấy với hai hàng rào lưới."

Đó là câu hỏi đúng. Ngay cả hai đoạn của cùng một hàng rào lưới cũng cho số đếm khác nhau. May rủi làm ra được một hiệu trung bình lớn đến đâu? Bạn có thể tra nó trong một công thức. Bạn cũng có thể đếm nó, với một đồng xu và lòng kiên nhẫn.

## Nếu hai chữ ấy không có nghĩa gì

Giả sử "rào cây" và "rào lưới" là những chữ rỗng, và hai đoạn của một cặp giống nhau ở mọi điều quan trọng. Khi đó cặp 1 vẫn có hai số đếm 6,5 và 3. Nhưng số nào mang chữ rào cây thì do một lần tung đồng xu. Đổi hai nhãn cho nhau, và hiệu 3,5 thành âm 3,5. Độ lớn giữ nguyên và dấu đảo lại.

@fig:l5-14-swap-strip cho thấy toàn bộ phép thử trong bốn bước.

::: mechanism mech:l5-14-swap-the-labels (Đếm xem may rủi làm được gì)
1. *Lấy các hiệu thật.* Mỗi cặp một con số, hàng rào cây trừ hàng rào lưới, và trung bình của chúng.
2. *Đổi nhãn ở một số cặp.* Ở đâu hai nhãn đổi chỗ, ở đó hiệu đổi dấu. Các số đếm vẫn như cũ.
3. *Làm theo mọi cách có thể.* Mỗi lần tính trung bình và đặt một chấm cho nó trên một đường thẳng.
4. *Tìm trung bình thật.* Đếm những cách xếp nhãn nằm xa số không bằng cách thật, hoặc xa hơn, ở cả hai phía.

::: figure fig:l5-14-swap-strip {fig=l5-14-swap-strip width=1 alt="Bốn hình, với ba cặp. Hình a: ba cột chỉ lên từ một đường số không, với 3,5, 2,5 và 5. Hình b: cột giữa đã đảo và chỉ xuống, âm 2,5. Hình c: tám chấm trên một đường của các trung bình từ âm 4 đến 4. Hình d: vẫn những chấm ấy, và hai chấm ở hai đầu được tô màu."}
Bốn bước chỉ với ba cặp đầu tiên. Ba cặp có thể mang nhãn theo tám cách.
:::
:::

Hãy làm trọn vẹn với ba cặp đầu tiên. Mỗi cặp trong ba cặp có thể giữ hoặc đổi nhãn, nên có $2 \times 2 \times 2 = 8$ cách xếp.

| Cặp 1 | Cặp 2 | Cặp 3 | Tổng | Trung bình |
| --- | --- | --- | --- | --- |
| 3,5 | 2,5 | 5 | 11 | 3,7 |
| 3,5 | -2,5 | 5 | 6 | 2 |
| -3,5 | 2,5 | 5 | 4 | 1,3 |
| 3,5 | 2,5 | -5 | 1 | 0,3 |
| -3,5 | -2,5 | 5 | -1 | -0,3 |
| 3,5 | -2,5 | -5 | -4 | -1,3 |
| -3,5 | 2,5 | -5 | -6 | -2 |
| -3,5 | -2,5 | -5 | -11 | -3,7 |

Hai trong tám cách nằm xa số không bằng trung bình thật: cách đầu và cách cuối. Hai trong tám là một phần tư. Nếu các nhãn không có nghĩa gì, cứ bốn nghiên cứu thì một nghiên cứu sẽ trông như thế này. Ba cặp không phân định được, dù cả ba đều đồng ý.

## Tám cặp, đếm cho hết

Với tám cặp có $2 \times 2 \times 2 \times 2 \times 2 \times 2 \times 2 \times 2 = 256$ cách xếp. Bạn không cần viết ra hết, vì chỉ những cách ở gần hai đầu là quan trọng.

::: example ex:l5-14-count-the-tail (Bao nhiêu trong 256 cách nằm xa đến thế?)
*Đỉnh.* Nếu mọi hiệu đều dương, tổng sẽ là $3.5 + 2.5 + 5 + 1 + 3 + 4 + 2 + 0.5 = 21.5$.

*Một dấu trừ tốn bao nhiêu.* Một hiệu chuyển thành âm làm tổng giảm đi hai lần độ lớn của nó. Trong dữ liệu thật chỉ có số 2 của cặp 7 là âm: $21.5 - 2 \times 2 = 17.5$.

*Những cách nào cao bằng, hoặc cao hơn?* Những cách mà các hiệu âm cộng lại nhiều nhất là 2. Có năm cách: không hiệu nào; chỉ số 0,5; chỉ số 1; số 0,5 và số 1; chỉ số 2, là cách thật.

*Đầu bên kia.* Đảo mọi dấu, và bạn có thêm năm cách ở đáy. Như vậy là 10 trong 256, và $10 / 256 = 0.039$.
:::

@fig:l5-14-all-swaps cho thấy 256 trung bình. Trung bình thật đứng xa ngoài sườn dốc.

::: figure fig:l5-14-all-swaps {fig=l5-14-all-swaps width=1 alt="Một đống 256 chấm trên một trục hiệu trung bình từ âm 3 đến 3. Đống cao nhất gần 0 và mỏng ở hai đầu. Năm chấm từ 2,2 trở ra ở bên phải và năm chấm từ âm 2,2 trở ra ở bên trái được tô màu, và một vạch đánh dấu trung bình thật, 2,2."}
Mỗi cách xếp nhãn của tám cặp là một chấm. Mười chấm màu nằm xa số không bằng trung bình thật, hoặc xa hơn.
:::

Nếu các nhãn không có nghĩa gì, khoảng bốn trong 100 nghiên cứu sẽ cho một trung bình xa số không đến thế. Như vậy là hiếm, chứ không phải không bao giờ. Tỉ lệ ấy là một [[p-value>|giá trị p]], cái đống là một [[null-distribution>|phân bố không]], và toàn bộ là một [[permutation-test>|phép thử hoán vị]]. Tập F4 dựng cả ba một cách kĩ lưỡng.

Hãy giữ một điều trong đầu. Tỉ lệ ấy được tính cho một thế giới mà trong đó các nhãn là rỗng. Nó không phải là khả năng để các nhãn rỗng.

## Một phép thử nhanh hơn

Hãy quên các độ lớn, và chỉ đếm xem ai thắng. Hàng rào cây thắng bảy trong tám cặp. Một cách xếp có tám lần thắng, và tám cách có bảy lần thắng. Như vậy là $1 + 8 = 9$, và tính cả phía bên kia là 18 trong 256: $18 / 256 = 0.07$. Đây là *phép thử dấu*. Nó nhanh, và nó vứt đi điều này: những lần thắng thì lớn còn lần thua thì không.

Phép thử nào được tính? Phép thử có trong kế hoạch. Nếu bạn thử cả hai rồi giữ con số nhỏ hơn, con số ấy không còn nghĩa như nó nói nữa. Tập F4 gọi việc này là [[p-hacking>|p-hacking]].

## Bao nhiêu, và chắc đến đâu?

Một tỉ lệ nhỏ nói rằng may rủi là một lời giải thích kém. Nó không nói hàng rào cây giàu hơn bao nhiêu. Để nói điều đó hãy cho hiệu trung bình, 2,2 loại, cùng với một khoảng. Phương pháp của Tập F4 cho [[confidence-interval>|khoảng tin cậy]] cho 0,3 đến 4,1 loại. Vậy hiệu có thể nhỏ hoặc lớn, và nghiên cứu này nói được ít về việc nó là bên nào.

::: check chk:l5-14-four-pairs
Bốn cặp có các hiệu 2, 1, 3 và -1. Có bao nhiêu cách xếp? Bao nhiêu cách xa số không bằng tổng thật, hoặc xa hơn? Bạn nói gì?
:::

## Mười phút

Ngồi vào bàn với một đồng xu. Viết tám độ lớn thành một cột: 3,5; 2,5; 5; 1; 3; 4; 2; 0,5. Tung đồng xu cho từng số: ngửa là cộng, sấp là trừ. Cộng lại rồi chia cho tám. Làm như thế mười lần và đánh dấu mười trung bình trên một đường thẳng. Đồng xu của bạn chạm tới 2,2 hoặc âm 2,2 mấy lần? Hãy chờ đợi không lần nào, hoặc một lần.

Đồng xu đã xong việc. An được nói gì với hàng xóm?
