---
title: May mắn đến sớm tạo ra cú trúng lớn
source: content/F5-mathematical-models-in-biology/12-small-numbers/07-early-luck-makes-jackpots.md
source_hash: "7bd60be2"
translator: agent:f5-ch12
reviewed_by: ""
---

Năm 1943, Salvador Luria và Max Delbrück công bố một bảng số đếm khó hiểu. Họ nuôi hai mươi mẻ vi khuẩn nhỏ, mỗi mẻ từ vài tế bào, và đếm các thể đột biến thuộc một loại trong mỗi mẻ. Trong mười một mẻ không có thể đột biến nào. Các mẻ khác có 1, 1, 3, 5, 5, 6, 35, 64 và 107 [@luria1943]. Ba mẻ chứa 206 trong 227 thể đột biến, và mọi mẻ đều được xử lí như nhau.

Tập E1 kể điều này cho thấy gì về đột biến. Ở đây ta hỏi câu hỏi của chương này: loại may rủi nào tạo ra một bảng như thế?

## Hai bảng số đếm

Luria và Delbrück có một bảng thứ hai. Họ lấy mười mẫu từ *một* mẻ cấy lớn và đếm thể đột biến trong mỗi mẫu: 14, 15, 13, 21, 15, 14, 26, 16, 20 và 13 [@luria1943]. Hãy làm phép thử của @sec:the-spread-of-a-count-at-rest cho cả hai bảng, và chia phương sai cho trung bình.

| Số đếm | Trung bình | Phương sai | Phương sai / trung bình |
| --- | --- | --- | --- |
| Mười mẫu của một mẻ cấy | 16,7 | 18,2 | 1,1 |
| Hai mươi mẻ cấy | 11,4 | 752 | 66 |

Trong các mẫu, mỗi thể đột biến rơi vào ống này hay ống kia một cách riêng lẻ, và tỉ số gần 1. Hai mươi mẻ cấy có tỉ số 66, nên các thể đột biến của chúng phải đến theo chùm. Các chùm ấy từ đâu ra, nếu mỗi lần đột biến chỉ xảy ra trong một tế bào?

## Một thể đột biến sớm có nhiều con cháu

Chúng đến từ sự tăng trưởng. Một tế bào phân chia thành hai, rồi bốn, rồi tám. Một đột biến xảy ra ở vòng cuối cùng tạo ra một thể đột biến. Cũng đột biến ấy, nếu xảy ra mười vòng trước khi kết thúc, tạo ra $2^{10} = 1024$ thể. @fig:f5-12-jackpot-trees cho thấy hai mẻ cấy nhỏ, mỗi mẻ có một đột biến.

::: figure fig:f5-12-jackpot-trees {fig=f5-12-jackpot-trees width=1 alt="Hai cây tế bào phân chia, mỗi cây từ một tế bào ở trên cùng đến mười sáu tế bào ở hàng thứ năm. Ô a, đột biến muộn: một tế bào ở hàng cuối được tô kín, và một ngôi sao đánh dấu lúc nó sinh ra. Ô b, đột biến sớm: một tế bào ở hàng thứ hai được tô kín, bên cạnh có một ngôi sao. Mọi con cháu của nó được tô kín, nên tám trong mười sáu tế bào ở hàng cuối là thể đột biến."}
Mỗi mẻ cấy có một đột biến, ở chỗ ngôi sao. (a) Đột biến đến ở vòng cuối và để lại 1 thể đột biến trong 16 tế bào. (b) Nó đến sớm hơn ba vòng và để lại 8. Đây là hình vẽ.
:::

Một đột biến sớm để lại nhiều thể đột biến, nhưng nó hiếm, vì lúc đầu có ít tế bào. Hai tác động này có cân bằng nhau không? Hãy cho một mẻ cấy tăng gấp đôi nhiều lần đến kích thước cuối cùng. Giả sử ở vòng cuối, khi một nửa của mọi lần phân chia diễn ra, ta kì vọng một đột biến mới. Ở vòng trước đó chỉ có một nửa số tế bào, nên ta kì vọng 1/2 đột biến, và mỗi thể đột biến như thế đã thành 2.

| Số vòng trước khi kết thúc | Số đột biến kì vọng | Số thể đột biến từ mỗi đột biến | Thêm vào trung bình | Thêm vào phương sai |
| --- | --- | --- | --- | --- |
| 0 | 1 | 1 | 1 | 1 |
| 1 | 1/2 | 2 | 1 | 2 |
| 2 | 1/4 | 4 | 1 | 4 |
| 3 | 1/8 | 8 | 1 | 8 |
| 9 | 1/512 | 512 | 1 | 512 |

Mỗi vòng thêm vào trung bình cùng một lượng, vì các vòng sớm hiếm hoi có sức nặng ngang với các vòng muộn thường gặp.

Với cột cuối, hãy nhớ lại quy tắc Poisson. Số đột biến trong một vòng là số đếm của các sự kiện độc lập, nên phương sai của nó bằng trung bình. Nếu mỗi sự kiện tạo ra $s$ thể đột biến, mọi số đếm được nhân với $s$, và phương sai được nhân với $s^2$. Ba vòng trước khi kết thúc, ta được $1/8 \times 8^2 = 8$. Vậy gần như toàn bộ phương sai đến từ các vòng sớm.

::: estimate est:f5-12-jackpot-ratio (Phương sai chia cho trung bình sau mười vòng)
Cộng các hàng của mười vòng, từ 0 đến 9 vòng trước khi kết thúc. Trung bình là 10. Phương sai là $1 + 2 + 4 + \dots + 512 = 1023$. Tỉ số là $1023/10 = 102$. Một số đếm của các sự kiện đơn lẻ sẽ có tỉ số 1.
:::

Trong mô hình này, mọi tế bào phân chia cùng nhịp, không tế bào nào chết, và thể đột biến phân chia nhanh như các tế bào khác. Tần số đột biến được chọn để bảng tính đơn giản. Mô hình giải thích vì sao tỉ số cao hơn 1 rất nhiều, và 102 không phải là dự đoán cho các mẻ cấy năm 1943.

## Phần lớn các mẻ cấy và trung bình

Trung bình của mười vòng là 10 thể đột biến, còn một mẻ cấy điển hình có ít hơn nhiều. Số đột biến kì vọng trong cả mười vòng là $1 + 1/2 + 1/4 + \dots$, tức gần bằng 2. Vậy một tỉ lệ $e^{-2} = 0.14$ của các mẻ cấy không có đột biến nào.

Trong các mẻ cấy của Luria và Delbrück, tỉ lệ này là 11 trên 20, hay 0,55. Cho $e^{-m} = 0.55$, và bạn được $m = -\ln 0.55 = 0.60$ đột biến trong một mẻ cấy. Như thế, các mẻ trống dẫn đến tần số đột biến [@luria1943].

::: check chk:f5-12-mean-of-jackpots
Trung bình của hai mươi mẻ cấy là 11,4. Trong hai mươi mẻ, bao nhiêu mẻ có từ 8 đến 15 thể đột biến? Điều này cho bạn biết gì về việc dùng trung bình để mô tả?
:::

## Một câu hỏi cho mỗi bảng số đếm

Với bất kì bảng số đếm nào, hãy chia phương sai cho trung bình và đọc kết quả như một manh mối.

- *Gần 1.* Các sự kiện có thể đến từng cái một và độc lập với nhau, như RNA thông tin của một gene đều đặn.
- *Cao hơn 1 rất nhiều.* Có gì đó đến theo chùm, hoặc các đơn vị khác nhau ở một điều mà chúng có chung. Các đợt RNA thông tin, các lứa con của động vật, các thể đột biến sớm và các tế bào không đều nhau đều gây ra điều này.
- *Thấp hơn 1 rất nhiều.* Có gì đó giữ trật tự, như với số nhiễm sắc thể trong một tế bào.
