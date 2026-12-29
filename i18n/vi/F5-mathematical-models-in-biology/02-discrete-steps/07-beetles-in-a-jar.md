---
title: Mọt bột trong lọ
source: content/F5-mathematical-models-in-biology/02-discrete-steps/07-beetles-in-a-jar.md
source_hash: "2615a07a"
translator: agent:f5-ch02
reviewed_by: ""
---

Mọt bột đỏ (*Tribolium castaneum*) là một côn trùng nhỏ màu nâu sống trong bột dự trữ. Cả đời nó nằm gọn trong một cái lọ. Trứng thành ấu trùng biết ăn, ấu trùng thành nhộng nằm yên, và từ nhộng chui ra con trưởng thành. Ấu trùng cũng ăn trứng, còn con trưởng thành ăn trứng và nhộng. Ở đây sự đông đúc tác động qua cái miệng.

Trong thập niên 1990 Robert Costantino, Robert Desharnais, James Cushing, Brian Dennis và về sau là Shandelle Henson dùng điều này cho một phép thử khó [@costantino1997; @dennis2001]. Họ nói trước ở mức điều chỉnh nào một cái lọ sẽ lắng xuống, chạy theo chu kì hay rơi vào hỗn loạn, rồi họ mới đếm.

## Ba con số và một bước

Nhộng và con trưởng thành làm những việc khác nhau, nên trạng thái có ba con số: $L$ ấu trùng đang ăn, $P$ nhộng cùng những con không còn ăn như ấu trùng, và $A$ con trưởng thành. Một bước là hai tuần, vào khoảng thời gian của giai đoạn ấu trùng và của giai đoạn nhộng. @fig:f5-02-beetle-jar có các ô.

::: figure fig:f5-02-beetle-jar {fig=f5-02-beetle-jar width=1 alt="Phần a: ba ô bo tròn có hình một ấu trùng, một nhộng và một con mọt trưởng thành. Mũi tên liền đi từ ấu trùng sang nhộng sang con trưởng thành, rồi trở lại dưới dạng trứng. Mũi tên đứt nét có dấu trừ đi từ ấu trùng và con trưởng thành tới trứng, và từ con trưởng thành tới nhộng. Phần b, c và d: số ấu trùng theo 80 tuần. Phần b lắng xuống gần 20, phần c có những đỉnh cao thấp khác nhau, phần d có một đỉnh cứ ba bước một lần."}
(a) Vòng đời của mọt bột. Mũi tên liền là những con đi tiếp, mũi tên đứt nét là số mất đi vì bị ăn. (b) đến (d) Số ấu trùng trong các lần chạy của mô hình. Các chấm này được tính ra, không phải số đếm. (b) Cái lọ không ai thay đổi. (c) $c_3 = 0.35$. (d) $c_3 = 0.50$.
:::

::: model mod:f5-02-beetles (Ấu trùng, nhộng và con trưởng thành) {lean="none: a set of assumptions about beetles, with fitted numbers from its source"}
*Giả định.* Mọi con trong một giai đoạn đều giống nhau. Mỗi kẻ ăn thêm vào nhân khả năng sống sót của một trứng hay một nhộng với cùng một hệ số. Thức ăn, độ ấm và chỗ ở giữ nguyên.

*Quy tắc.*
$$ L_{t+1} = b A_t\, e^{-c_1 L_t - c_2 A_t}, $$
$$ P_{t+1} = (1 - d_1)\, L_t, $$
$$ A_{t+1} = P_t\, e^{-c_3 A_t} + (1 - d_2)\, A_t. $$

*Mô hình hỏng ở đâu.* Vài giai đoạn tụt xuống còn mấy con. Quy tắc cho một trung bình, và may rủi quyết định phần xung quanh nó.
:::

Mỗi con trưởng thành cho $b$ ấu trùng trong một bước, bớt đi những con đã bị ăn khi còn là trứng. Hàm mũ ở đây lại là hệ số đông đúc của @eq:f5-02-ricker. Ở dòng thứ ba, nhộng phải lọt qua đám con trưởng thành. Nhóm tìm ra $b = 10.45$ ấu trùng cho mỗi con trưởng thành, $c_1 = 0.0173$ và $c_2 = 0.0131$ cho trứng, và $d_1 = 0.20$ [@dennis2001].

::: example ex:f5-02-beetle-step (Một bước trong lọ)
Mỗi lọ bắt đầu với $L = 250$, $P = 5$ và $A = 100$. Trong một cách xử lí, $c_3 = 0.35$ và $d_2 = 0.96$. Số ấu trùng sau hai tuần là
$$ 10.45 \times 100 \times e^{-0.0173 \times 250 - 0.0131 \times 100} = 1045 \times e^{-5.64} = 3.7. $$
Số nhộng là $0.80 \times 250 = 200$. Số con trưởng thành là $5 \times e^{-35} + 0.04 \times 100 = 4$. Vậy cái lọ đi từ $(250, 5, 100)$ đến $(4, 200, 4)$. Bước sau cho $(37, 3, 50)$: khi chỉ có 4 con trưởng thành ở quanh, một phần tư của 200 nhộng đã lọt qua.
:::

## Điều được đoán trước và điều được đếm

::: evidence ev:f5-02-beetles (Một quy tắc có thể nói trước lọ nào có con số hoang dại không?)
*Câu hỏi.* Một quần thể thật có đi từ đứng yên sang chu kì và hỗn loạn, như quy tắc nói, khi người ta vặn một tham số không?

*Phương pháp.* Nhóm khớp quy tắc với một thí nghiệm trước đó và chọn các mức điều chỉnh từ nó. Rồi họ dựng 24 lọ, để trong bóng tối ở 32 °C. Ở mỗi lần đếm, hai tuần một lần trong 80 tuần, họ dùng tay bớt đi hoặc thêm vào con trưởng thành. Bằng cách này $d_2$ được giữ ở 0,96, và $c_3$ ở một trong bảy giá trị từ 0 đến 1. Mỗi cách xử lí nhận ba lọ theo lối rút thăm [@dennis2001].

*Đối chứng.* Ba lọ khác, trong số 24 lọ, không bị thay đổi số con trưởng thành. Với chúng, quy tắc nói trước là sẽ lắng xuống.

*Kết quả.* Quy tắc, với các con số được khớp lại theo mọi lọ, cho sự đứng yên ở đối chứng và hỗn loạn ở $c_3 = 0.05$. Ở 0,25 nó cho chu kì tám bước, ở 0,35 lại là hỗn loạn, ở 0,50 là chu kì ba bước, và ở 1,00 là chu kì sáu bước. Nó giải thích khoảng 90 phần trăm biến động của số ấu trùng từ lần đếm này sang lần đếm sau, và 98 phần trăm với nhộng [@dennis2001].

*Loại trừ.* Nó loại trừ khả năng thời tiết hay một chỗ đặt xấu làm ra những con số hoang dại. Chỉ có cách xử lí con trưởng thành là khác nhau.

*Còn bỏ ngỏ.* Các lọ được giữ đúng đường bằng tay, nên chúng không cho thấy mọt trong nhà máy xay là hỗn loạn. Và hỗn loạn được suy ra chứ không được nhìn thấy: trong 2 000 lần khớp với dữ liệu rút lại từ các độ lệch, 83,5 phần trăm cho hỗn loạn ở 0,35, và các lần khác thì không [@dennis2001].
:::

Phép thử hỏi liệu một quy tắc với một bộ số có theo được tám cách xử lí hay không. Và mức 0,50 nằm trên một mức có hỗn loạn, thế mà nó lại đều đặn: cao, thấp, thấp, cao, thấp, thấp.

::: check chk:f5-02-second-beetle-step
Một lọ có 37 ấu trùng, 3 nhộng và 50 con trưởng thành, với $c_3 = 0.35$ và $d_2 = 0.96$. Hãy tìm số nhộng và số con trưởng thành sau một bước.
:::

::: check chk:f5-02-why-hold-by-hand
Vì sao nhóm bớt và thêm con trưởng thành bằng tay? Nếu họ chỉ quan sát 24 lọ thì bạn sẽ không biết được điều gì?
:::
