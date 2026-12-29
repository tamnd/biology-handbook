---
title: Tóm tắt
source: content/F5-mathematical-models-in-biology/12-small-numbers/summary.md
source_hash: "477e071c"
translator: agent:f5-ch12
reviewed_by: ""
---

@fig:f5-12-summary chứa ba kết quả của chương.

::: figure fig:f5-12-summary {fig=f5-12-summary width=1 alt="Ô a, số đếm ổn định: một ô có một mũi tên vào ghi k và một mũi tên ra ghi g n, phía trên một ngọn đồi nhỏ gồm các cột. Ô b, một đàn nhỏ: ba đường bậc thang từ cùng một điểm xuất phát, trong đó một đường kết thúc ở số không, và công thức d trên b luỹ thừa n 0. Ô c, may rủi và tăng trưởng: một cây tế bào có một nhánh sớm được tô kín."}
Cả chương trong ba hình. (a) Các bước lên và xuống ngẫu nhiên tạo thành một ngọn đồi có phương sai bằng trung bình. (b) Một đàn nhỏ có thể chấm dứt dù sinh nhiều hơn chết. (c) Sự tăng trưởng nhân lên điều mà một chuyện tình cờ sớm đã bắt đầu.
:::

Hai gene có cùng công tắc trong một tế bào *E. coli* cho ánh sáng không đều nhau. Phần riêng của độ nhiễu là may rủi ở từng gene, và phần chung là khác biệt của cả tế bào (@ev:f5-12-two-colours). Hai phần cộng theo bình phương, và cả hai đều lớn hơn khi tế bào tạo ít protein hơn (@sec:two-colours-in-one-cell).

Trong một mô hình có may rủi, mỗi mũi tên là một xác suất. Trong một khoảng ngắn $dt$, số đếm tăng với xác suất $k\,dt$ và giảm với xác suất $g\,n\,dt$ (@mod:f5-12-birth-and-death). May rủi của từng lần sinh và từng lần chết này là [biến động ngẫu nhiên sinh tử]{.idx} (@def:f5-12-demographic-stochasticity). Trung bình trên nhiều tế bào vẫn tuân theo phương trình trơn (@sec:chance-steps-of-a-count).

Khi ổn định, các bước nhảy lên và xuống cân bằng ở mỗi ranh giới. Điều này cho [phân phối Poisson]{.idx} với trung bình $m = k/g$ và phương sai cũng bằng $m$ (@law:f5-12-poisson). Độ tản tương đối là $1/\sqrt{m}$. Các gene đều đặn của nấm men có tỉ số phương sai trên trung bình gần 1, còn các gene đáp lại galactose có tỉ số khoảng 9 đến 14 (@sec:the-spread-of-a-count-at-rest).

[Thuật toán Gillespie]{.idx} chạy ra một lịch sử có thể có (@alg:f5-12-gillespie). Một số ngẫu nhiên cho biết khi nào có bước tiếp theo, $w = -\ln u/a$. Số thứ hai cho biết đó là bước nào, theo phần mà tốc độ của bước ấy chiếm (@sec:the-method-of-gillespie).

Một quần thể có tốc độ sinh $b$ cao hơn tốc độ chết $d$ vẫn tuyệt chủng vì không may với xác suất $(d/b)^{n_0}$ (@law:f5-12-extinction). Với các tốc độ của chim robin đen, xác suất này là 0,83 cho một con cái và 0,003 cho ba mươi con. Loại may rủi đến với mọi con vật cùng lúc không có trong công thức (@sec:dying-out-by-bad-luck).

Mười đàn hạt đậu cho thấy điều tương tự trên bàn: trung bình ở gần mức ban đầu, và một số đàn đã trống (@sec:a-colony-of-beans).

Khi may rủi gặp sự tăng trưởng, một chuyện tình cờ sớm trở thành một chuyện lớn. Đột biến sớm thì hiếm và để lại nhiều thể đột biến, nên vài mẻ cấy chứa gần như tất cả (@est:f5-12-jackpot-ratio). Tỉ số phương sai trên trung bình cao hơn 1 rất nhiều là dấu hiệu của các chùm (@sec:early-luck-makes-jackpots).

Cùng một quy tắc chạy từ RNA thông tin đến hòn đảo, và chỉ có thời gian của một bước là khác (@sec:small-numbers-across-scales).

Trung bình có thể không mô tả trường hợp nào nằm sau nó, và một quần thể đang tăng không phải là an toàn (@sec:wrong-ideas-about-small-numbers).

## Thuật ngữ mới

| Thuật ngữ | Phần |
| --- | --- |
| độ nhiễu | @sec:two-colours-in-one-cell |
| biến động ngẫu nhiên sinh tử | @sec:chance-steps-of-a-count |
| phân phối Poisson | @sec:the-spread-of-a-count-at-rest |
| đợt | @sec:the-spread-of-a-count-at-rest |
| thuật toán Gillespie | @sec:the-method-of-gillespie |

## Kí hiệu

| Kí hiệu | Ý nghĩa |
| --- | --- |
| $t$ | thời gian |
| $n$ | số lượng đang có lúc này |
| $k$ | số lượng được tạo ra trong một đơn vị thời gian |
| $g$ | tốc độ mất của mỗi cái |
| $m$ | trung bình khi ổn định, $k/g$ |
| $p(n)$ | xác suất để thấy $n$ cái |
| $a$ | tốc độ để một điều bất kì xảy ra |
| $w$ | thời gian chờ đến sự kiện tiếp theo |
| $u$ | số ngẫu nhiên giữa 0 và 1 |
| $b$ | tốc độ sinh của mỗi cá thể |
| $d$ | tốc độ chết của mỗi cá thể |
| $q$ | xác suất để dòng dõi của một cá thể tuyệt chủng |

## Nhớ lại

::: check chk:f5-12-recall
1. Biến động ngẫu nhiên sinh tử là gì?
2. Một số đếm được tạo ra với tốc độ $k$ và mất đi với tốc độ $g$ cho mỗi cái. Xác suất của một bước lên và của một bước xuống trong một khoảng ngắn $dt$ là bao nhiêu?
3. Khi ổn định, phương sai và trung bình của một số đếm như vậy liên hệ với nhau thế nào?
4. Tỉ lệ tế bào không chứa bản sao nào là bao nhiêu?
5. Ở mỗi vòng, thuật toán Gillespie hỏi hai câu hỏi nào?
6. Xác suất tuyệt chủng phụ thuộc thế nào vào số cá thể lúc đầu?
7. Hai màu trong một tế bào tách hai loại độ nhiễu như thế nào?
8. Vì sao vài mẻ cấy vi khuẩn chứa gần như mọi thể đột biến?
9. Một phương trình tốc độ với sự tạo ra đều đặn và sự mất đi theo tỉ lệ ổn định ở mức nào? (Chương 3.)
10. Một phương trình tốc độ nói điều gì? (Chương 3.)
11. Tốc độ tăng trưởng tính trên mỗi cá thể thay đổi ra sao khi một quần thể đến gần giới hạn trên của nó? (Chương 4.)
:::
