---
title: Tóm tắt
source: content/F4-experiments-and-statistics/06-look-first/summary.md
source_hash: 18f49e38
translator: agent:f4-ch06
reviewed_by: ""
---

- Nhìn dữ liệu trước mọi phép thử. Một phép thử biến dữ liệu thành một quyết định và không cảnh báo được bạn khi dữ liệu không phải loại nó được dựng ra để xử lí, nên bạn vẽ các phép đo và đọc bản vẽ trước (@sec:plot-before-you-test). Một biểu đồ cho thấy phần giữa, độ trải, mọi giá trị xa và hình dạng, tất cả cùng một lúc, nơi một con số đơn lẻ chỉ cho thấy phần giữa.
- Với một mẫu nhỏ, vẽ từng điểm (@def:f4-06-strip-plot). Với ít điểm bạn không mất gì khi cho thấy hết chúng, và bạn đọc độ trải cùng mọi giá trị lẻ ngay từ bức tranh.
- Trung vị là phần giữa của dữ liệu đã sắp xếp, và một giá trị xa đơn lẻ không kéo nó được như nó kéo trung bình (@def:f4-06-median). Các tứ phân vị cắt dữ liệu thành bốn, nên nửa giữa nằm giữa tứ phân vị dưới và tứ phân vị trên (@def:f4-06-quartiles), và năm con số nhỏ nhất, tứ phân vị dưới, trung vị, tứ phân vị trên và lớn nhất làm thành tóm tắt năm số (@def:f4-06-five-number-summary).
- Một biểu đồ hộp vẽ tóm tắt năm số thành một bức tranh nhỏ: một hộp cho nửa giữa, một đường cho trung vị, các râu tới các đầu gần, và một điểm riêng cho một giá trị xa (@def:f4-06-box-plot). Nó cho thấy hình dạng của một mẫu lớn chỉ một cái liếc và cho bạn xếp nhiều nhóm cạnh nhau.
- Một cột với một thanh sai số mang hai con số, trung bình và một độ trải, và hai con số ấy khớp nhau với nhiều hình dạng khác nhau, nên bốn tập dữ liệu khác nhau có thể cho cùng một cột (@sec:when-a-bar-hides-the-shape). Vẽ hình dạng trước; chỉ báo một cột một khi bạn đã thấy nhóm là một bướu đều duy nhất.

@fig:f4-06-summary đặt chương lên một bức tranh.

::: figure fig:f4-06-summary {fig=f4-06-summary width=0.9 alt="Một bức tranh đơn về thói quen nhìn trước. Bên trái một cột trơn với một thanh sai số bị gạch chéo bằng hai nét, ghi là cột, chưa đủ. Một mũi tên trỏ sang phải tới cùng dữ liệu vẽ theo hai cách tốt hơn: một cột gồm mọi điểm, và cạnh nó một biểu đồ hộp mà hộp ghi là nửa giữa, đường bên trong ghi là trung vị, và các râu vươn tới các giá trị nhỏ nhất và lớn nhất. Một dòng ngang trên đỉnh viết nhìn dữ liệu trước mọi phép thử. Một ghi chú bên dưới viết mọi điểm, rồi trung vị và độ trải."}
Chương trong một bức tranh. Che các nhãn và nói vì sao cột tự nó chưa đủ, cột gồm các điểm cho thấy gì mà cái cột giấu, và mỗi phần của biểu đồ hộp đại diện cho gì.
:::

## Thuật ngữ mới

| Thuật ngữ mới | Mục |
| --- | --- |
| biểu đồ dải | @sec:show-every-point |
| trung vị | @sec:the-middle-and-the-spread |
| các tứ phân vị | @sec:the-middle-and-the-spread |
| tóm tắt năm số | @sec:the-middle-and-the-spread |
| biểu đồ hộp | @sec:the-box-plot |

## Kí hiệu

Chương này không dùng kí hiệu nào. Các ý là một cách vẽ và đọc dữ liệu, và các cách đo độ trải mang kí hiệu bắt đầu ở Chương 7.

## Nhớ lại

Gấp sách lại và trả lời ra giấy. Câu cuối đi về phía trước trong tập sách này.

::: check chk:f4-06-recall
1. Vì sao một con số đơn lẻ, như trung bình, có thể dẫn bạn đi lạc về một nhóm phép đo?
2. Trung vị là gì, và vì sao một giá trị xa không kéo nó như nó kéo trung bình?
3. Tứ phân vị dưới và tứ phân vị trên là gì, và cái gì nằm giữa chúng?
4. Gọi tên các phần của một biểu đồ hộp và nói mỗi phần đại diện cho gì.
5. Bốn tập dữ liệu khác nhau có thể cho cùng một cột với cùng một thanh sai số thế nào?
6. Khi nào bạn vẽ từng điểm, và khi nào bạn vẽ một biểu đồ hộp thay vào đó? (Chương này, nhìn tới các mẫu lớn hơn của Chương 7.)
:::
