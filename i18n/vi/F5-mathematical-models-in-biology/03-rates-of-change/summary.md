---
title: Tóm tắt
source: content/F5-mathematical-models-in-biology/03-rates-of-change/summary.md
source_hash: "4f3cd14b"
translator: agent:f5-ch03
reviewed_by: ""
---

@fig:f5-03-summary gói cả chương vào một trang.

::: figure fig:f5-03-summary {fig=f5-03-summary width=1 alt="Hai sơ đồ ô, dưới mỗi sơ đồ là một đồ thị. Bên trái: một ô với một mũi tên đi ra ghi g x, và một đường cong hạ dần về không, với các dấu ở một nửa và một phần tư sau những khoảng thời gian bằng nhau. Bên phải: một ô với một mũi tên đi vào ghi k và một mũi tên đi ra ghi g x, và một đường cong đi lên tới một đường đứt nét ghi k trên g, với các dấu ở một nửa và ba phần tư sau cũng những khoảng thời gian ấy."}
Hai câu của chương. Bên trái: chỉ có những phần bằng nhau mất đi. Bên phải: có thêm một dòng không đổi đi vào. Thời gian giảm một nửa như nhau ở cả hai bên, vì sự mất đi quyết định nó.
:::

Một quy tắc theo bước trở thành một tốc độ khi bước co lại. Lượng thay đổi chia cho thời gian ổn định ở một giá trị, đó là đạo hàm (@der:f5-03-step-to-rate, @eq:f5-03-growth, @sec:from-a-step-to-a-rate).

Một [phương trình tốc độ]{.idx} nói: sự thay đổi là cái đi vào trừ cái đi ra (@def:f5-03-rate-equation). "Tổng cộng" là một số hạng không đổi, và "cho mỗi cái" là một số hạng nhân với trạng thái (@fig:f5-03-boxes-and-arrows, @sec:reading-an-equation-of-change).

[Suy giảm theo hàm mũ]{.idx} là sự mất đi những phần bằng nhau (@def:f5-03-exponential-decay). Lượng còn lại là $c_0\,e^{-g t}$, và mỗi thời gian bán huỷ $\ln 2/g$ lấy đi một nửa lượng đang có (@eq:f5-03-decay-solution, @eq:f5-03-half-life, @sec:caffeine-fades-in-equal-shares). Trên giấy logarit, nó cho một đường thẳng, còn sự mất theo lượng bằng nhau thì không (@fig:f5-03-two-rules, @ev:f5-03-caffeine-scales, @sec:testing-decay-on-log-paper).

Khi mọi thứ được tạo ra với tốc độ không đổi và mất đi theo những phần bằng nhau, con số đi tới mức $k/g$ từ bất kì giá trị ban đầu nào (@eq:f5-03-rest, @mod:f5-03-make-lose). Khoảng cách tới mức ấy mới là cái suy giảm, nên sự mất đi quyết định nhịp độ (@der:f5-03-to-rest, @ev:f5-03-one-cell-cycle). Con số không bao giờ xuống dưới không (@prop:f5-03-never-negative, @sec:making-and-losing-at-once).

Một vật ấm mất những phần bằng nhau của độ lệch so với căn phòng (@eq:f5-03-cooling). Trứng cút theo quy luật này một cách gần đúng, và bạn có thể thử nó với hai cái ly (@ev:f5-03-quail-eggs, @lab:f5-03-tea-cools, @sec:tea-cools-by-its-gap).

Phép [kiểm tra thứ nguyên]{.idx} tìm ra những chữ bị thiếu và những đồng hồ bị lẫn, nhưng không tìm ra được một câu chuyện sai (@def:f5-03-dimensional-check, @sec:check-the-units-of-a-rate).

Cũng phương trình ấy chạy từ vài phút trong một vi khuẩn tới một tuần trên mặt ao (@sec:rates-of-change-across-scales).

Có năm ý sai thường gặp, và phần lớn đến từ việc nghĩ theo lượng chứ không theo phần (@sec:rates-of-change-wrong-ideas).

## Thuật ngữ mới

| Thuật ngữ | Mục |
|---|---|
| phương trình tốc độ | @sec:reading-an-equation-of-change |
| suy giảm theo hàm mũ | @sec:caffeine-fades-in-equal-shares |
| kiểm tra thứ nguyên | @sec:check-the-units-of-a-rate |

## Ký hiệu

| Ký hiệu | Nghĩa | Mục |
|---|---|---|
| $N$ | số cây | @sec:from-a-step-to-a-rate |
| $r$ | tốc độ tăng trưởng của mỗi cây | @sec:from-a-step-to-a-rate |
| $t$ | thời gian | @sec:from-a-step-to-a-rate |
| $x$ | số thứ có trong ô | @sec:reading-an-equation-of-change |
| $k$ | tốc độ đi vào ô | @sec:reading-an-equation-of-change |
| $g$ | tốc độ mất của mỗi cái | @sec:reading-an-equation-of-change |
| $c$ | nồng độ caffeine trong máu | @sec:caffeine-fades-in-equal-shares |
| $t_{1/2}$ | thời gian để mất một nửa | @sec:caffeine-fades-in-equal-shares |
| $y$ | khoảng cách từ ô tới mức cân bằng của nó | @sec:making-and-losing-at-once |
| $\tau$ | thời gian lưu trung bình | @sec:making-and-losing-at-once |
| $T$ | nhiệt độ | @sec:tea-cools-by-its-gap |
| $u$ | độ lệch giữa một nhiệt độ và nhiệt độ phòng | @sec:tea-cools-by-its-gap |

## Nhắc lại

::: check chk:f5-03-recall
1. Hãy nói $dx/dt = k - g\,x$ bằng lời.
2. Vì sao vẫn còn một tốc độ khi bước đã co lại tới không còn gì?
3. Vì sao sự suy giảm theo phần bằng nhau cho một đường thẳng trên giấy logarit?
4. Cái gì quyết định thời gian để tới gần mức cân bằng, $k$ hay $g$?
5. Đại lượng nào của một ly trà suy giảm theo những phần bằng nhau?
6. Nêu ba lỗi mà phép kiểm tra đơn vị không tìm ra được.
7. Thời gian bán huỷ và thời gian lưu trung bình, cái nào dài hơn, và gấp bao nhiêu lần?
8. Từ Chương 1: bạn phải nói ba điều gì về một mô hình trước khi dùng nó?
9. Từ Chương 2: làm sao có được con số sau một bước từ con số trước đó?
10. Từ Chương 2: vì sao một quy tắc theo bước hợp với một loài côn trùng mỗi năm đẻ một lứa?
:::
