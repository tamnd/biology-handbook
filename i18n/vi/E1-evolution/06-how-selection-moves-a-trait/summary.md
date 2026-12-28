---
title: Tóm tắt
source: content/E1-evolution/06-how-selection-moves-a-trait/summary.md
source_hash: f712cd77
translator: agent:e1-ch06
reviewed_by: ""
---

@fig:e1-06-summary giữ cả chương trên một trang.

::: figure fig:e1-06-summary {fig=e1-06-summary width=1 alt="Một hình vẽ gồm ba hàng. Hàng trên, một gene: một thanh ghi tỉ lệ của A trước chọn lọc, một mũi tên, một thanh có tỉ lệ lớn hơn; bên cạnh là một đường cong đi xuống của một allele lặn ẩn mình, và hai đường cong gặp nhau ở nơi cặp hỗn hợp sống tốt nhất. Hàng giữa, một tính trạng: ba đường cong thích nghi nhỏ, một dốc, một đồi và một thung lũng, với các tên vận động, ổn định và phân hoá. Hàng dưới, thế hệ sau: hai ngọn đồi với khoảng cách S giữa mọi con vật và các bố mẹ được chọn, và ngọn đồi thứ ba dịch đi R, bằng h bình phương lần S."}
Trên: các bản sao của một gene. Giữa: dạng của giá trị thích nghi dọc theo một tính trạng. Dưới: thế hệ sau dịch đi bao xa. Các đường cong được vẽ cho một ví dụ.
:::

Chọn lọc trên một gene là việc đếm bản sao. Hãy cho mỗi kiểu gene giá trị thích nghi tương đối của nó, tìm [giá trị thích nghi trung bình]{.idx} $\bar{w}$ (@def:e1-06-mean-fitness), và đếm các bản sao trong số sống sót. Tỉ lệ của một allele thay đổi một lượng bằng $pq$ nhân với lợi thế của allele, chia cho giá trị thích nghi trung bình (@prop:e1-06-allele-change). Chuột nai trong các khu rào đã cho thấy một thay đổi như thế trong vài tháng (@ev:e1-06-pens, @sec:one-generation-by-hand).

Con đường qua nhiều thế hệ phụ thuộc vào thể dị hợp. Một allele lặn gây chết giảm theo 1/2, 1/3, 1/4 và cứ thế, nhanh lúc đầu rồi ngày càng chậm, vì nó ẩn trong các thể mang (@eq:e1-06-lethal-share, @ev:e1-06-beetles). Một allele lặn có lợi phải chờ lâu mới tăng (@sec:many-generations).

Khi có [ưu thế thể dị hợp]{.idx}, không allele nào thắng (@def:e1-06-heterozygote-advantage). Chọn lọc đưa tỉ lệ đến một điểm cân bằng và giữ nó ở đó (@prin:e1-06-balance). Các quần thể ruồi đi đến cùng một điểm cân bằng từ cả hai phía (@ev:e1-06-flies), và allele hồng cầu hình liềm phổ biến ở nơi sốt rét phổ biến (@ex:e1-06-sickle-balance, @sec:heterozygote-advantage).

Trên một tính trạng có nhiều giá trị, chọn lọc có một dạng. [Chọn lọc vận động]{.idx} ưu tiên một đầu, [chọn lọc ổn định]{.idx} ưu tiên khoảng giữa, và [chọn lọc phân hoá]{.idx} ưu tiên cả hai đầu (@def:e1-06-directional, @def:e1-06-stabilising, @def:e1-06-disruptive). Cân nặng lúc sinh ở London cho thấy dạng thứ hai, và mỏ của chim cắn hạt cho thấy dạng thứ ba (@sec:three-shapes-of-selection).

Với một tính trạng do nhiều gene chi phối, bạn đo bố mẹ và con. [Chênh lệch chọn lọc]{.idx} $S$ là khoảng vượt trội của bố mẹ được chọn so với trung bình của tất cả (@def:e1-06-selection-differential). Hệ số di truyền $h^2$ là độ dốc của con theo bố mẹ. Nó thuộc về một quần thể trong điều kiện sống của nó, không thuộc về một cá thể (@sec:parents-and-their-young).

Tích của hai số đó là [đáp ứng chọn lọc]{.idx}: $R = h^2 S$, [phương trình nhà chọn giống]{.idx} (@prop:e1-06-breeders-equation). Một phép thử với ong nghệ và một mô phỏng đều khớp với nó (@ev:e1-06-bumblebees, @sim:e1-06-breeder). Nó đúng cho một thế hệ, và sai khi các điều kiện của nó không đúng, như ở hươu đỏ (@sec:the-breeders-equation).

Phương trình Price đúng cho mọi bảng bố mẹ và con (@prop:e1-06-price). Nó tách thay đổi của một trung bình thành phần chọn lọc, đo bằng một hiệp phương sai, và phần thay đổi từ bố mẹ sang chính con của chúng (@sec:prices-equation).

Cũng những bước ấy nối một trình tự DNA, một bộ lông, một con cú và một quần thể, theo những đồng hồ từ một mùa đến hàng nghìn năm (@sec:selection-across-scales). Không bước nào chứa một nhu cầu hay một kế hoạch (@sec:selection-wrong-ideas).

## Thuật ngữ mới

| Thuật ngữ | Mục |
| --- | --- |
| giá trị thích nghi trung bình | @sec:one-generation-by-hand |
| ưu thế thể dị hợp | @sec:heterozygote-advantage |
| chọn lọc vận động | @sec:three-shapes-of-selection |
| chọn lọc ổn định | @sec:three-shapes-of-selection |
| chọn lọc phân hoá | @sec:three-shapes-of-selection |
| chênh lệch chọn lọc | @sec:parents-and-their-young |
| đáp ứng chọn lọc | @sec:the-breeders-equation |
| phương trình nhà chọn giống | @sec:the-breeders-equation |

## Kí hiệu

| Kí hiệu | Nghĩa | Mục |
| --- | --- | --- |
| $p$ | tỉ lệ của allele $A$ trong quần thể | @sec:one-generation-by-hand |
| $q$ | tỉ lệ của allele $a$ trong quần thể | @sec:one-generation-by-hand |
| $w$ | giá trị thích nghi tương đối | @sec:one-generation-by-hand |
| $\bar{w}$ | giá trị thích nghi trung bình của quần thể | @sec:one-generation-by-hand |
| $t$ | số thế hệ | @sec:many-generations |
| $z$ | giá trị của tính trạng | @sec:parents-and-their-young |
| $\bar{z}$ | giá trị trung bình của tính trạng | @sec:parents-and-their-young |
| $S$ | chênh lệch chọn lọc | @sec:parents-and-their-young |
| $h^2$ | hệ số di truyền | @sec:parents-and-their-young |
| $R$ | đáp ứng chọn lọc | @sec:the-breeders-equation |
| $d$ | thay đổi của tính trạng từ bố mẹ sang con | @sec:prices-equation |

## Nhớ lại

::: check chk:e1-06-recall
1. Vì sao chỉ có tỉ số của các giá trị thích nghi là quan trọng với tỉ lệ của một allele?
2. Khi nào thừa số $pq$ lớn nhất, và điều đó có nghĩa gì với tốc độ của chọn lọc?
3. Một allele lặn gây chết có tỉ lệ 1/4. Ba giá trị tiếp theo của nó là gì?
4. Ba giá trị thích nghi phải thế nào để chọn lọc giữ lại cả hai allele?
5. Hãy vẽ ba dạng của chọn lọc theo trí nhớ, và cho mỗi dạng một trường hợp.
6. $S$, $h^2$ và $R$ là gì, mỗi thứ trong một câu?
7. Hai phần của phương trình Price là gì?
8. Từ Chương 2: chọn lọc tự nhiên cần ba điều gì?
9. Từ Chương 5: hai dòng bắt đầu với tỉ số 1 trên 1, và dòng thứ nhất có giá trị thích nghi tương đối 1,1. Tỉ số sau hai thế hệ là bao nhiêu?
10. Từ Tập G1, Chương 15: vì sao một tính trạng do nhiều gene chi phối biến thiên trơn tru?
:::
