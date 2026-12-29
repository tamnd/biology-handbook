---
title: Tóm tắt
source: content/F5-mathematical-models-in-biology/10-epidemics/summary.md
source_hash: "5e6ab551"
translator: agent:f5-ch10
reviewed_by: ""
---

@fig:f5-10-summary gói cả chương trong một bức tranh.

::: figure fig:f5-10-summary {fig=f5-10-summary width=1 alt="Bên trái: các ô S, I và R thành một hàng với hai mũi tên. Bên phải: đường cong của đợt dịch, với ngưỡng ở đỉnh của nó và một phần người cảm nhiễm còn lại ở cuối. Ba dòng ở dưới: lớn lên khi ở trên N chia R không; đỉnh ở N chia R không; kết thúc với 1 trừ z còn lại."}
Một đợt dịch, từ ngưỡng tới những người còn lại.
:::

- **Ba chiếc ô.** Mô hình SIR phân loại mọi người bằng một câu hỏi và di chuyển họ bằng hai dòng, $\beta S I/N$ và $\gamma I$. Tổng của các ô luôn là $N$ (@mod:f5-10-sir).
- **Ngưỡng.** Số người bệnh tăng khi $S$ ở trên $N/R_0$ và giảm khi $S$ ở dưới, với $R_0 = \beta/\gamma$ (@def:f5-10-threshold). $R_0$ nói bao nhiêu, $\beta - \gamma$ nói nhanh thế nào.
- **Đỉnh dịch.** Chỗ quay đầu tới khi $S$ đi qua ngưỡng. Sau đó vẫn còn ca nhiễm (@mech:f5-10-rise-and-fall).
- **Quy mô cuối cùng.** Tỉ lệ người nhiễm là nghiệm của $z = 1 - e^{-R_0 z}$. Có một đợt dịch khi và chỉ khi $R_0$ lớn hơn 1, và còn lại một số người cảm nhiễm (@prop:f5-10-final-size). Căn bệnh hết người bệnh trước.
- **Một phép thử.** Với ngôi trường năm 1978, mô hình khớp số em nằm giường và trượt số em đã mắc bệnh, 747 so với 512. Nằm giường không giống với đang lây, và có thể một số em đã có miễn dịch (@sec:a-good-fit-and-a-wrong-forecast).
- **Tiêm chủng.** Một đợt dịch không thể lớn lên khi hơn $1 - 1/R_0$ số người có miễn dịch. Dưới tỉ lệ ấy, miễn dịch vẫn che chở cả những người không có nó (@sec:vaccination-in-the-model).
- **Bị bỏ qua.** Trẻ sinh ra, mùa, may rủi, tiếp xúc không đều và hành vi thay đổi. Trẻ sinh ra và mùa mang tới những con sóng hai năm của bệnh sởi (@sec:what-three-boxes-leave-out).
- **Ý sai và các thang.** Hồi kết không cần một mầm bệnh yếu đi, và $R_0$ thuộc về mầm bệnh cùng với một lối sống (@sec:epidemics-wrong-ideas, @sec:epidemics-across-scales).

## Thuật ngữ mới

| Thuật ngữ | Phần |
| --- | --- |
| mô hình SIR | @sec:three-boxes-of-people |
| ngưỡng bùng phát dịch | @sec:when-an-outbreak-can-grow |
| quy mô cuối cùng | @sec:the-final-size-of-an-outbreak |

## Nhớ lại

::: check chk:f5-10-recall
1. Hãy viết ba phương trình của mô hình và nói mỗi phương trình bằng lời.
2. Ngưỡng là gì, và bạn tìm nó từ phương trình cho $I$ ra sao?
3. Ở đỉnh dịch, điều gì đúng với mỗi người bệnh?
4. Vì sao trong mô hình ô $S$ không thể cạn?
5. Với một $R_0$ cho trước, bạn tìm $z$ bằng máy tính bỏ túi ra sao?
6. Hai con số nào của ngôi trường năm 1978 không thể cùng đúng trong mô hình đơn giản?
7. Với $R_0 = 5$, tỉ lệ nào phải có miễn dịch?
8. Từ Tập F1: một con số nhân đôi sau mỗi ba ngày. Trong 30 ngày nó tăng lên bao nhiêu lần?
9. Từ Chương 1: giả định của mô hình là gì, và vì sao một mũi tên vắng mặt có thể là một giả định?
10. Từ Chương 3: một thứ phân rã với tốc độ \qty{0.5}{d^{-1}}. Sau hai ngày còn lại bao nhiêu phần?
:::
