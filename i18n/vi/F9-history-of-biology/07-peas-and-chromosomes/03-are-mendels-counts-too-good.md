---
title: Số đếm của Mendel có quá đẹp không?
source: content/F9-history-of-biology/07-peas-and-chromosomes/03-are-mendels-counts-too-good.md
source_hash: "01ba1974"
translator: agent:f9-ch07
reviewed_by: ""
---

Năm 1911 R. A. Fisher là một sinh viên ở Cambridge, 21 tuổi, và ông nói chuyện trước các sinh viên khác. Ông nhắc qua rằng các kết quả của Mendel đều nằm trong giới hạn của sai số có thể xảy ra, và rằng điều này đáng chú ý [@pires2010]. Một tỉ lệ đếm được thỉnh thoảng phải lệch khá xa tỉ lệ thật. Các tỉ lệ của Mendel thì không.

Mục này làm phép tính. Mục sau hỏi ai hoặc cái gì đã làm cho các số đếm đẹp đến thế.

## Bảy bảng tính bằng tay

Đây là bảy phép lai theo dõi một tính trạng. Các số đếm là của Mendel [@mendel1866].

| Tính trạng | Đếm được | $\chi^2$ |
| --- | --- | --- |
| hạt trơn hoặc nhăn | 5 474 và 1 850 | 0,263 |
| hạt vàng hoặc xanh | 6 022 và 2 001 | 0,015 |
| vỏ hạt nâu xám hoặc trắng | 705 và 224 | 0,391 |
| quả căng hoặc thắt | 882 và 299 | 0,064 |
| quả xanh hoặc vàng | 428 và 152 | 0,451 |
| hoa dọc thân hoặc ở ngọn | 651 và 207 | 0,350 |
| thân cao hoặc thấp | 787 và 277 | 0,607 |

: Bảy phép lai năm 1866 ở thế hệ phân li 3 trên 1. {#tbl:f9-07-seven}

::: example ex:f9-07-round-seeds (Tính đầy đủ dòng đầu)
Mendel đếm 7 324 hạt từ 253 cây lai. Ba phần tư là 5 493 và một phần tư là 1 831. Cả hai số đếm đều lệch 19 hạt. Vậy $\chi^2 = \frac{19^2}{5493} + \frac{19^2}{1831} = 0.263$.
:::

Một dòng thì trông tốt. Cả bảy dòng cho thấy một điều khác. @fig:f9-07-seven-ratios vẽ bảy tỉ lệ cùng bề rộng mà ngẫu nhiên cho chúng. Với những số đếm trung thực, khoảng một phần ba số chấm phải nằm ngoài thanh một sai số chuẩn của mình. Ở đây không chấm nào nằm ngoài.

::: figure fig:f9-07-seven-ratios {fig=f9-07-seven-ratios width=1 alt="Bảy hàng, mỗi hàng một tính trạng. Trục là tỉ lệ của dạng trội, với một đường đứt nét ở 75 phần trăm. Mỗi hàng có một thanh xám rộng một sai số chuẩn về mỗi phía của 75 và một chấm đỏ cho tỉ lệ đếm được, từ 73,8 đến 75,9. Cả bảy chấm đều nằm trong thanh của mình."}
Bảy phép lai của @tbl:f9-07-seven. Chấm đỏ: tỉ lệ của dạng trội mà Mendel đếm được. Thanh xám: 75 phần trăm, với một sai số chuẩn về mỗi phía cho một số đếm cỡ ấy.
:::

## Vì sao số trung bình bằng số lớp trừ một

$\chi^2$ nên lớn cỡ nào khi tỉ lệ đúng và chỉ có ngẫu nhiên tác động? Hãy thử trường hợp nhỏ nhất trước: một hạt và hai lớp, với xác suất $\frac34$ và $\frac14$. Số đếm kì vọng là 0,75 và 0,25.

| Hạt là | Xác suất | $\chi^2$ | Xác suất nhân $\chi^2$ |
| --- | --- | --- | --- |
| trơn | $\frac34$ | $\frac{0.25^2}{0.75} + \frac{0.25^2}{0.25} = \frac13$ | $\frac14$ |
| nhăn | $\frac14$ | $\frac{0.75^2}{0.75} + \frac{0.75^2}{0.25} = 3$ | $\frac34$ |

: Hai điều mà một hạt có thể làm. Cột cuối cộng lại bằng 1. {#tbl:f9-07-one-seed}

::: proposition prop:f9-07-mean-of-chi-square (Số trung bình của khi bình phương)
Cho $n \ge 1$ hạt rơi vào $k$ lớp, mỗi hạt độc lập với các hạt khác, với các xác suất $p_1, \dots, p_k$. Mỗi xác suất lớn hơn 0, và tổng của chúng bằng 1. Gọi $O_i$ là số đếm trong lớp $i$, và
$$ \chi^2 = \sum_{i=1}^{k} \frac{(O_i - n p_i)^2}{n p_i}. $$
Khi đó số trung bình của $\chi^2$ là $k - 1$, với mọi $n$.
:::

::: proof
Xét lớp $i$. Mỗi hạt rơi vào lớp này với xác suất $p_i$, nên hãy cho hạt giá trị 1 nếu nó rơi vào và 0 nếu không. Số trung bình của giá trị này là $p_i$, và phương sai của nó là $p_i(1-p_i)$. Số đếm $O_i$ là tổng của $n$ giá trị như thế. Số trung bình của nó là $n p_i$. Các hạt độc lập, nên các phương sai cộng lại, và số trung bình của $(O_i - n p_i)^2$ là $n p_i (1 - p_i)$.

Chia cho $n p_i$. Số trung bình của phần thuộc lớp $i$ là $1 - p_i$. Bây giờ cộng $k$ lớp lại. Các số 1 cộng thành $k$, và các xác suất cộng thành 1, nên số trung bình của cả tổng là $k - 1$.
:::

Số hạt đã biến mất khỏi công thức. Với bốn mươi hạt hay tám nghìn hạt, một $\chi^2$ trung thực cho hai lớp trung bình vẫn bằng 1. Tập G1 gọi $k - 1$ là số [[degrees-of-freedom>|bậc tự do]] (@sec:degrees-of-freedom-and-a-critical-value). Ở đây bạn thấy con số ấy từ đâu ra.

Vậy với bảy phép lai, số trung bình của tổng là 7. Cột cuối của @tbl:f9-07-seven cộng lại bằng 2,14. Trong các loạt đếm trung thực, tổng nhỏ cỡ này xuất hiện khoảng 5 lần trong 100, nên đây là bằng chứng yếu. Nhưng Mendel in nhiều hơn bảy bảng.

::: lab lab:f9-07-mendels-counts-again (Đếm lại Mendel) {kind=data data=mendel-counts minutes=70}
*Câu hỏi.* Gộp chung lại, các số đếm năm 1866 có nằm xa tỉ lệ kì vọng đúng như ngẫu nhiên trung thực sẽ đặt chúng không?

*Dự đoán của bạn.* Trong 23 bảng, bao nhiêu bảng sẽ có $\chi^2$ lớn hơn $k - 1$: khoảng một nửa, nhiều hơn, hay ít hơn?

*Các bước.*

1. Mở tệp `mendel-counts.csv`. Những dòng có cùng tên trong cột `table` thuộc về nhau. Cột `chance` chứa tỉ lệ mà quy tắc của Mendel cho.
2. Với mỗi bảng, cộng các số đếm để được $n$. Số đếm kì vọng của một lớp là $n$ nhân với xác suất của lớp. Tính $\chi^2$ như trong @ex:f9-07-round-seeds. Làm nhóm `F2` bằng tay và các nhóm khác bằng một chương trình bảng tính.
3. Với mỗi nhóm, cộng các $\chi^2$ lại, và cộng các $k - 1$ lại. Bỏ nhóm `extra` ra ngoài: những cây mọc từ hạt của nó đã được đếm trong nhóm `two`.
4. So sánh các tổng của bạn với @tbl:f9-07-groups.

*Điều bạn sẽ thấy.* Tổng cho mọi nhóm là 41,6, và số trung bình là 84. Hai trong 23 bảng nằm trên số trung bình của mình: phép thử màu quả với 2,0 và phép thử chiều dài thân với 1,28.

*Điều gì có thể sai.* Luật của tổng coi các bảng là độc lập. Hai mươi cây xét riêng là một phần của hai bảng đầu, nên hạt của chúng bị đếm hai lần. Bỏ chúng ra, tổng là 29,1 với số trung bình 64. Bức tranh vẫn thế.
:::

| Nhóm | $\chi^2$, tổng | Trung bình, tổng của $k-1$ | Xác suất của một tổng nhỏ như vậy |
| --- | --- | --- | --- |
| bảy phép lai, 3 trên 1 | 2,14 | 7 | 0,05 |
| tám phép thử, 2 trên 1 | 5,17 | 8 | 0,26 |
| hai tính trạng | 2,81 | 8 | 0,05 |
| ba tính trạng | 15,32 | 26 | 0,05 |
| hạt phấn và trứng | 3,67 | 15 | 0,001 |
| hai mươi cây xét riêng | 12,49 | 20 | 0,10 |
| tất cả | 41,61 | 84 | 0,00003 |

: Các nhóm của Fisher, tính lại từ bộ dữ liệu. Cột cuối là phép tính của chúng tôi từ luật khi bình phương. {#tbl:f9-07-groups}

Năm 1936 Fisher, lúc ấy đã là giáo sư, in tổng này. Bảng của ông nói rằng ngẫu nhiên cho mức phù hợp tốt như thế hoặc tốt hơn trong 7 trên 100 000 loạt. Luật chính xác cho khoảng 3, và một mô phỏng trên máy tính của Pires và Branco cho 2 [@fisher1936; @pires2010]. @fig:f9-07-chi-groups cho thấy Mendel ở rất xa trong phần đuôi. Phần lớn các nhóm đứng riêng thì qua được. Tất cả gộp lại thì không.

::: figure fig:f9-07-chi-groups {fig=f9-07-chi-groups width=1 alt="Phần a: với mỗi nhóm trong sáu nhóm, một thanh trắng cho số trung bình của khi bình phương và một thanh đỏ ngắn hơn cho giá trị từ số đếm của Mendel. Phần b: một đường cong hình chuông theo tổng khi bình phương, với đỉnh gần 84. Một vạch đỏ đứng ở 41,6, xa hẳn về đầu mỏng bên trái."}
**(a)** Với mỗi nhóm, số trung bình của $\chi^2$ khi ngẫu nhiên trung thực (trắng) và giá trị từ số đếm của Mendel (đỏ). **(b)** Luật của tổng với 84 bậc tự do, với tổng của Mendel màu đỏ.
:::

Hãy để ý con số này không nói gì. Nó không nói rằng các tỉ lệ sai. Chúng đã được đếm lại nhiều lần. Nó không nói ai đã làm gì. Một xác suất nhỏ bảo bạn đi tìm một nguyên nhân khác, và có thể có nhiều nguyên nhân.

::: check chk:f9-07-dice
Một bạn cùng lớp gieo xúc xắc 600 lần và báo cáo 100, 100, 100, 100, 100 và 100. $\chi^2$ bằng bao nhiêu, và số trung bình của nó với một con xúc xắc cân đối là bao nhiêu? Bạn có gọi đây là bằng chứng tốt nhất có thể có cho một con xúc xắc cân đối không?
:::
