import { IsString, IsNotEmpty } from 'class-validator';
import { ApiProperty } from '@nestjs/swagger';

export class CreateProjectDto {
  @ApiProperty({ example: 'A documentary about space exploration' })
  @IsString()
  @IsNotEmpty()
  theme: string;
}
